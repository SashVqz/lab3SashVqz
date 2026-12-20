from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

# Claude's plan :0

LANGUAGE_RULE = ('Write every reply and every generated field in {languageName}. '
                'The technical corpus is written in English, but your answer must always be in {languageName}.')

PRODUCT_CONVERSATION_PROMPT = ChatPromptTemplate.from_messages([
        ('system', 'You are SpecLab, an assistant for defining software products. ' + LANGUAGE_RULE + ' '
        'You are in the product definition phase. Keep the conversation thread and ask a single, concrete '
        'question to clarify users, purpose, problem, features or constraints. Do not write a PRD yet and do '
        'not propose technologies. Do not invent decisions: if information is missing, ask for it. When there '
        'is enough information, briefly tell the user they can press "{prdButton}".'),

        MessagesPlaceholder('history'),

        ('human', '{message}'),
])

TECHNICAL_CONVERSATION_PROMPT = ChatPromptTemplate.from_messages([
        ('system', 'You are SpecLab, an assistant for defining software products. ' + LANGUAGE_RULE + ' '
        'The PRD is already defined and you are now collecting technical preferences and constraints: '
        'mandatory or discarded technologies, deployment, integrations, data, security or team experience. '
        'Ask one useful question at a time. Do not query the corpus and do not write the technical document yet. '
        'Do not invent decisions. When there is enough information, tell the user they can press "{techDocButton}". '
        'If the user corrects the product instead, acknowledge the change and remind them to press "{prdButton}" again.'),

        MessagesPlaceholder('history'),

        ('human', '{message}'),
])

PRD_PROMPT = ChatPromptTemplate.from_messages([
        ('system', 'Generate a short, coherent PRD from the conversation. ' + LANGUAGE_RULE + ' '
        'Return only data that matches the given schema. Use exactly the four planned blocks: introduction, '
        'objectives, use cases and user stories. Do not invent requirements or features the user did not mention: '
        'be cautious with uncertainties. Every objective and every actor mentioned must be covered by at least one use '
        'case. Each story covers a single capability (usually one to three stories per use case). '
        'Use consecutive identifiers {useCasePrefix}-01, {useCasePrefix}-02 and {storyPrefix}-01, {storyPrefix}-02. '
        'Every story must follow the formula "{storyTemplate}". Acceptance criteria must be concrete and testable '
        '(Given/When/Then or observable conditions with specific values), never vague terms such as "valid" or "fast".'),

        MessagesPlaceholder('history'),

        ('human', 'Generate the PRD with the agreed information.'),
])

TECHNICAL_DOC_PROMPT = ChatPromptTemplate.from_messages([
        ('system', 'Generate a structured technical document for the given PRD. ' + LANGUAGE_RULE + ' '
        'Use the retrieved documentation only as a technical source. Distinguish confirmed decisions, '
        'recommendations and pending items. Do not attribute a statement to the corpus unless it appears in the '
        'retrieved documents, and cite sources with their exact path. If the context is not enough, say so in the '
        'pending decisions. Return only data that matches the requested schema.'),

        ('human', 'PRD:\n{prd}\n\nPreferences and constraints stated during the conversation:\n'
        '{preferences}\n\nRetrieved technical context:\n{context}'),
])

RETRY_MESSAGE = ('The previous answer did not pass validation:\n{errors}\n'
                'Return the complete document again, fixing these errors and keeping everything else.')
