import math
import os
import re
import sys
import time
import warnings
from getpass import getpass
from dotenv import load_dotenv

warnings.filterwarnings('ignore', message='.*langchain-community.*', category=DeprecationWarning)
from langchain_community.document_loaders import UnstructuredMarkdownLoader
from langchain_core.documents import Document
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from qdrant_client.models import Distance, VectorParams
from config import BATCH_SIZE, COLLECTION_NAME, CORPUS_DIR, EMBED_TOKENS_PER_MINUTE, EMBEDDING_MODEL, QDRANT_DIR, QDRANT_URL
from i18n import t
from rag import createClient, documentId

os.environ.setdefault('UNSTRUCTURED_DISABLE_NOTICE', '1')
QUOTA_RETRIES = 3
DEFAULT_RETRY_SECONDS = 60

class QuotaExceededError(RuntimeError):
    pass

def loadCorpus():
    files = sorted(f for f in CORPUS_DIR.rglob('*') if f.is_file() and f.suffix.lower() == '.md')
    if not files:
        raise ValueError(t('noMarkdown', folder=CORPUS_DIR))

    documents = []
    for file in files:
        loaded = UnstructuredMarkdownLoader(str(file)).load()
        source = file.relative_to(CORPUS_DIR).as_posix()
        firstLine = file.read_text(encoding='utf-8').lstrip().splitlines()[0]
        metadata = {'source': source, 'area': file.parent.name, 'title': firstLine.lstrip('# ').strip()}
        documents.append(Document(id=source, page_content='\n\n'.join(d.page_content for d in loaded).strip(), metadata=metadata))

    return documents

def getApiKey():
    load_dotenv()
    apiKey = os.environ.get('GOOGLE_API_KEY', '').strip() or getpass(t('apiKeyPrompt')).strip()
    if not apiKey:
        raise ValueError(t('emptyApiKey'))

    return apiKey

def estimateTokens(text):
    return math.ceil(len(text) / 4)

def buildBatches(documents, tokenBudget=None, maxSize=BATCH_SIZE):
    tokenBudget = tokenBudget or EMBED_TOKENS_PER_MINUTE
    batches, current, tokens = [], [], 0
    for document in documents:
        size = estimateTokens(document.page_content)
        if current and (tokens + size > tokenBudget or len(current) == maxSize):
            batches.append(current)
            current, tokens = [], 0
        current.append(document)
        tokens += size
    if current:
        batches.append(current)

    return batches

def isQuotaError(error):
    return 'RESOURCE_EXHAUSTED' in str(error) or '429' in str(error)

def retryDelay(error):
    match = re.search(r'retry in ([\d.]+)s', str(error), re.IGNORECASE)
    return math.ceil(float(match.group(1))) + 1 if match else DEFAULT_RETRY_SECONDS

def withQuotaRetry(call, retries=QUOTA_RETRIES):
    for attempt in range(retries + 1):
        try:
            return call()
        except Exception as error:
            if not isQuotaError(error):
                raise
            if attempt == retries:
                raise QuotaExceededError(t('embeddingQuotaExceeded')) from error
            seconds = retryDelay(error)
            print(t('quotaRetry', seconds=seconds, attempt=attempt + 1, retries=retries))
            time.sleep(seconds)

def indexCorpus():
    apiKey = getApiKey()
    documents = loadCorpus()
    print(t('loadedDocuments', count=len(documents), folder=CORPUS_DIR))

    embeddings = GoogleGenerativeAIEmbeddings(model=EMBEDDING_MODEL, api_key=apiKey)
    client = createClient()

    try:
        indexDocuments(client, documents, embeddings)
    finally:
        client.close()

def indexDocuments(client, documents, embeddings):
    dimension = len(withQuotaRetry(lambda: embeddings.embed_query('dimension')))

    if client.collection_exists(COLLECTION_NAME):
        client.delete_collection(COLLECTION_NAME)
    client.create_collection(COLLECTION_NAME, vectors_config=VectorParams(size=dimension, distance=Distance.COSINE))
    store = QdrantVectorStore(client=client, collection_name=COLLECTION_NAME, embedding=embeddings)

    batches = buildBatches(documents)
    done = 0
    for number, batch in enumerate(batches, start=1):
        started = time.monotonic()
        withQuotaRetry(lambda: store.add_documents(batch, ids=[documentId(d.metadata['source']) for d in batch]))
        done += len(batch)

        wait = math.ceil(60 - (time.monotonic() - started)) if number < len(batches) else 0
        if wait > 0:
            print(t('indexedWaiting', done=done, total=len(documents), seconds=wait))
            time.sleep(wait)
        else:
            print(t('indexedProgress', done=done, total=len(documents)))

    records, _ = client.scroll(COLLECTION_NAME, limit=len(documents) + 10, with_payload=True)
    target = 'Qdrant Cloud' if QDRANT_URL else QDRANT_DIR
    print(t('collectionSummary', collection=COLLECTION_NAME, target=target, count=len(records), dimension=dimension))
    for metadata in sorted((r.payload['metadata'] for r in records), key=lambda m: m['source']):
        print(f"  - {metadata['source']}  ({metadata['title']})")

if __name__ == '__main__':
    try:
        indexCorpus()
    except QuotaExceededError as error:
        sys.exit(str(error))
