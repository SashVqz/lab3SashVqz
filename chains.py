from concurrent.futures import ThreadPoolExecutor, TimeoutError as FutureTimeout
from dataclasses import dataclass, field
from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import ValidationError
import config
from i18n import t
from prompts import PRD_PROMPT, PRODUCT_CONVERSATION_PROMPT, RETRY_MESSAGE, TECHNICAL_CONVERSATION_PROMPT, TECHNICAL_DOC_PROMPT
from rag import CorpusNotIndexedError, formatContext, getSources
from schemas import Prd, TechnicalDocument, summarizeErrors

MAX_QUERY_LENGTH = 500
CALL_EXECUTOR = ThreadPoolExecutor(max_workers=4)

class ProviderError(RuntimeError):
    def __init__(self, message, retryable=False):
        super().__init__(message)
        self.retryable = retryable

@dataclass
class GenerationResult:
    ok: bool
    value: object = None
    errors: list = field(default_factory=list)
    sources: list = field(default_factory=list)
    query: str = ''
    attempts: int = 0
    notice: str = ''

def createLlm(apiKey, model=config.MODELS[0], temperature=config.TEMPERATURE):
    if not (apiKey or '').strip():
        raise ProviderError(t('missingApiKey'))

    return ChatGoogleGenerativeAI(model=model, api_key=apiKey.strip(), temperature=temperature, timeout=config.LLM_TIMEOUT, client_args={'timeout': config.LLM_TIMEOUT}, max_retries=1)

def createLlms(apiKey, model=config.MODELS[0], temperature=config.TEMPERATURE):
    fallbacks = [m for m in config.MODELS if m != model][:1]

    return [createLlm(apiKey, name, temperature) for name in [model] + fallbacks]

def modelName(llm):
    return str(getattr(llm, 'model', type(llm).__name__)).removeprefix('models/')

def languageVariables():
    return {
        'languageName': config.LANGUAGE_NAMES[config.LANGUAGE],
        'prdButton': t('generatePrdButton'),
        'techDocButton': t('generateTechDocButton'),
        'storyTemplate': t('storyTemplate'),
        'useCasePrefix': config.USE_CASE_PREFIX,
        'storyPrefix': config.STORY_PREFIX,
    }

def providerMessage(error):
    text = str(error)
    if 'Timeout' in type(error).__name__ or 'timed out' in text.lower() or 'DEADLINE_EXCEEDED' in text:
        return t('requestTimeout')
    if 'RESOURCE_EXHAUSTED' in text or '429' in text:
        return t('quotaExceeded')
    if '503' in text or 'UNAVAILABLE' in text:
        return t('modelUnavailable')
    if 'API_KEY_INVALID' in text or 'API key not valid' in text or 'PERMISSION_DENIED' in text:
        return t('invalidApiKey')
    if isinstance(error, (ConnectionError, TimeoutError)) or 'Connect' in type(error).__name__:
        return t('networkError')

    return t('providerError', detail=text.strip().splitlines()[0][:200] if text.strip() else type(error).__name__)

def callProvider(call, limit=None):
    try:
        return CALL_EXECUTOR.submit(call).result(timeout=limit or config.CALL_LIMIT)
    except FutureTimeout as error:
        raise ProviderError(t('requestTimeout'), retryable=True) from error
    except (ProviderError, CorpusNotIndexedError):
        raise
    except Exception as error:
        message = providerMessage(error)
        raise ProviderError(message, retryable=message in (t('modelUnavailable'), t('requestTimeout'))) from error

def invokeWithFallback(llms, call):
    llms = llms if isinstance(llms, list) else [llms]
    for index, llm in enumerate(llms):
        try:
            output = callProvider(lambda: call(llm))
            notice = t('modelFallback', failed=modelName(llms[0]), used=modelName(llm)) if index else ''
            return output, llm, notice
        except ProviderError as error:
            if not error.retryable or index == len(llms) - 1:
                raise

def answerConversation(message, history, phase, llm):
    prompt = PRODUCT_CONVERSATION_PROMPT if phase == 'product' else TECHNICAL_CONVERSATION_PROMPT
    variables = {**languageVariables(), 'history': history, 'message': message}
    response, _, notice = invokeWithFallback(llm, lambda model: (prompt | model).invoke(variables))

    return response.text, notice

def errorLines(error):
    current = error
    while current is not None:
        if isinstance(current, ValidationError):
            return summarizeErrors(current)
        current = current.__cause__ or current.__context__

    text = str(error).strip()
    return [text.splitlines()[0][:300] if text else t('emptyOutput')]

def generateStructured(messages, schema, llm, context=None, maxRetries=1):
    llms = llm if isinstance(llm, list) else [llm]
    errors, notice = [], ''
    for attempt in range(maxRetries + 1):
        if attempt:
            messages = messages + [HumanMessage(RETRY_MESSAGE.format(errors='\n'.join(f'- {e}' for e in errors)))]

        try:
            output, used, fallbackNotice = invokeWithFallback(llms, lambda model: model.with_structured_output(schema, include_raw=True).invoke(messages))
        except ProviderError as error:
            return GenerationResult(ok=False, errors=[str(error)], attempts=attempt + 1, notice=notice)

        if fallbackNotice:
            notice, llms = fallbackNotice, [used]

        if output.get('parsing_error') is not None:
            errors = errorLines(output['parsing_error'])
            continue

        if output.get('parsed') is None:
            errors = [t('emptyOutput')]
            continue

        try:
            parsed = output['parsed']
            data = parsed.model_dump() if hasattr(parsed, 'model_dump') else parsed
            return GenerationResult(ok=True, value=schema.model_validate(data, context=context), attempts=attempt + 1, notice=notice)

        except ValidationError as error:
            errors = summarizeErrors(error)

    return GenerationResult(ok=False, errors=[t('invalidOutput')] + errors, attempts=maxRetries + 1, notice=notice)

def generatePrd(history, llm, maxRetries=1):
    messages = PRD_PROMPT.format_messages(**languageVariables(), history=history)

    return generateStructured(messages, Prd, llm, maxRetries=maxRetries)

def buildSearchQuery(prdMarkdown, preferences):
    lines = [line.strip() for line in prdMarkdown.splitlines()]
    summary = next((line for line in lines if line and not line.startswith(('#', '-', '|'))), '')
    query = ' '.join(part for part in [(preferences or '').strip(), summary] if part)

    return query[:MAX_QUERY_LENGTH]

def generateTechnicalDoc(prdMarkdown, preferences, llm, retriever, maxRetries=1):
    query = buildSearchQuery(prdMarkdown, preferences)
    try:
        documents = callProvider(lambda: retriever(query, config.SEARCH_K))
    except (ProviderError, CorpusNotIndexedError) as error:
        return GenerationResult(ok=False, errors=[str(error)], query=query)

    sources = getSources(documents)
    messages = TECHNICAL_DOC_PROMPT.format_messages(**languageVariables(), prd=prdMarkdown,
                                                    preferences=(preferences or '').strip() or '-', context=formatContext(documents))
    result = generateStructured(messages, TechnicalDocument, llm, context={'validSources': sources}, maxRetries=maxRetries)
    result.sources, result.query = sources, query

    return result
