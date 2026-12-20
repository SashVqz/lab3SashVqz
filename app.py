from contextlib import contextmanager
import streamlit as st
import config
from chains import ProviderError, answerConversation, createLlms, generatePrd, generateTechnicalDoc
from exporters import prdToMarkdown, storiesToCsv, technicalDocToMarkdown
from i18n import t
from rag import CorpusNotIndexedError, checkCorpus, createClient, retrieveDocuments

st.set_page_config(page_title='SpecLab')
st.title('SpecLab')
st.caption('Lab 3 · Álvaro Vázquez')

def initState():
    defaults = {
        'messages': [],
        'techPreferences': [],
        'prd': None,
        'prdMarkdown': None,
        'technicalDoc': None,
        'technicalDocMarkdown': None,
        'storiesCsv': None,
        'retrievedSources': [],
        'prdPending': False,
        'technicalDocPending': False,
        'error': None,
        'notices': [],
    }
    for key, value in defaults.items():
        st.session_state.setdefault(key, value)

@st.cache_resource
def qdrantClient():
    return createClient()

def corpusClient():
    if not config.QDRANT_URL and not config.QDRANT_DIR.exists():
        return None
    try:
        return qdrantClient()
    except RuntimeError as error:
        if 'already accessed' in str(error):
            raise CorpusNotIndexedError(t('qdrantLocked')) from error
        raise

def currentPhase():
    return 'product' if st.session_state.prd is None else 'technical'

def chatHistory():
    return [('human' if m['role'] == 'user' else 'ai', m['content']) for m in st.session_state.messages]

def getLlms(settings):
    try:
        return createLlms(settings['apiKey'], settings['model'], config.TEMPERATURE)
    except ProviderError as error:
        st.session_state.error = str(error)
        return None

@contextmanager
def waiting():
    placeholder = st.empty()
    placeholder.caption(t('waiting'))
    try:
        yield
    finally:
        placeholder.empty()

def addNotice(text):
    if text:
        st.session_state.notices.append(text)

def renderSidebar():
    with st.sidebar:
        model = st.selectbox(t('modelLabel'), config.MODELS)
        apiKey = config.GOOGLE_API_KEY or st.text_input(t('apiKeyLabel'), type='password').strip()
        try:
            checkCorpus(corpusClient())
        except CorpusNotIndexedError as error:
            st.error(str(error))
        if st.button(t('resetButton')):
            st.session_state.clear()
            st.rerun()

    return {'apiKey': apiKey, 'model': model}

def handleMessage(prompt, settings):
    state = st.session_state
    history, phase = chatHistory(), currentPhase()
    state.messages.append({'role': 'user', 'content': prompt})
    if phase == 'technical':
        state.techPreferences.append(prompt)
        state.prdPending = True
        state.technicalDocPending = state.technicalDoc is not None

    llms = getLlms(settings)
    if llms is None:
        return
    try:
        with waiting():
            reply, notice = answerConversation(prompt, history, phase, llms)
        state.messages.append({'role': 'assistant', 'content': reply})
        addNotice(notice)
    except ProviderError as error:
        state.error = str(error)

def handleGeneratePrd(settings):
    state = st.session_state
    llms = getLlms(settings)
    if llms is None:
        return
    with waiting():
        result = generatePrd(chatHistory(), llms)
    addNotice(result.notice)
    if not result.ok:
        state.error = '\n\n'.join(result.errors)
        return

    state.prd, state.prdMarkdown, state.storiesCsv = result.value, prdToMarkdown(result.value), storiesToCsv(result.value)
    state.prdPending = False
    state.technicalDocPending = state.technicalDoc is not None  # it was built from the previous PRD

def handleGenerateTechnicalDoc(settings):
    state = st.session_state
    llms = getLlms(settings)
    if llms is None:
        return
    retriever = lambda query, k: retrieveDocuments(query, settings['apiKey'], k, client=corpusClient())
    preferences = '\n'.join(f'- {p}' for p in state.techPreferences)
    with waiting():
        result = generateTechnicalDoc(state.prdMarkdown, preferences, llms, retriever)
    addNotice(result.notice)
    if not result.ok:
        state.error = '\n\n'.join(result.errors)
        return

    state.technicalDoc, state.technicalDocMarkdown = result.value, technicalDocToMarkdown(result.value)
    state.retrievedSources = result.sources
    state.technicalDocPending = False

def renderMessage(message):
    label = t('userLabel') if message['role'] == 'user' else t('assistantLabel')
    st.markdown(f"**{label}**  \n{message['content']}")

def renderChat(settings):
    state = st.session_state
    chat = st.container()
    with chat:
        for message in state.messages:
            renderMessage(message)

    prompt = st.container().chat_input(t('chatPlaceholder'), disabled=not settings['apiKey'])
    if prompt:
        with chat:
            renderMessage({'role': 'user', 'content': prompt})
            handleMessage(prompt, settings)
        st.rerun()

    left, right = st.columns(2)
    if left.button(t('generatePrdButton'), disabled=not (settings['apiKey'] and state.messages), use_container_width=True):
        handleGeneratePrd(settings)
        st.rerun()
    if right.button(t('generateTechDocButton'), disabled=not (settings['apiKey'] and state.prd), use_container_width=True):
        handleGenerateTechnicalDoc(settings)
        st.rerun()

def renderNotices(settings):
    state = st.session_state
    if not settings['apiKey']:
        st.error(t('missingApiKey'))
    if state.error:
        st.error(state.error)
        state.error = None
    for notice in state.notices:
        st.caption(notice)
    state.notices = []

def renderDocuments():
    state = st.session_state
    if state.prd is None:
        return
    prdTab, techDocTab = st.tabs([t('prdTab'), t('techDocTab')])
    with prdTab:
        if state.prdPending:
            st.warning(t('prdPendingWarning'))
        st.markdown(state.prdMarkdown)
        st.download_button(t('downloadPrdButton'), state.prdMarkdown, 'prd.md', 'text/markdown')
        st.download_button(t('downloadCsvButton'), state.storiesCsv, 'stories.csv', 'text/csv')
    with techDocTab:
        if state.technicalDoc is None:
            st.caption(t('noTechDocYet'))
            return
        if state.technicalDocPending:
            st.warning(t('techDocPendingWarning'))
        st.markdown(state.technicalDocMarkdown)
        st.markdown(f"**{t('sourcesTitle')}**\n\n" + '\n'.join(f'- `{source}`' for source in state.retrievedSources))
        st.download_button(t('downloadTechDocButton'), state.technicalDocMarkdown, 'technicalDocument.md', 'text/markdown')

initState()
settings = renderSidebar()
renderChat(settings)
renderNotices(settings)
renderDocuments()
