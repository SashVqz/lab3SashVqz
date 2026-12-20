import uuid
from functools import lru_cache
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient
import config
from i18n import t

class CorpusNotIndexedError(RuntimeError):
    pass

def documentId(source):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, f'speclab/{source}'))

def createClient():
    if config.QDRANT_URL:
        return QdrantClient(url=config.QDRANT_URL, api_key=config.QDRANT_API_KEY)

    return QdrantClient(path=str(config.QDRANT_DIR))

@lru_cache(maxsize=1)
def getClient():
    return createClient()

def checkCorpus(client=None):
    if client is None and not config.QDRANT_URL and not config.QDRANT_DIR.exists():
        raise CorpusNotIndexedError(t('corpusMissing', folder=config.QDRANT_DIR.name))

    client = client or getClient()
    if not client.collection_exists(config.COLLECTION_NAME):
        raise CorpusNotIndexedError(t('collectionMissing', collection=config.COLLECTION_NAME))

    total = client.count(config.COLLECTION_NAME, exact=True).count
    if total == 0:
        raise CorpusNotIndexedError(t('collectionEmpty', collection=config.COLLECTION_NAME))

    return total

def retrieveDocuments(query, apiKey, k, client=None, embeddings=None):
    checkCorpus(client)
    embeddings = embeddings or GoogleGenerativeAIEmbeddings(model=config.EMBEDDING_MODEL, api_key=apiKey, client_args={'timeout': config.EMBEDDING_TIMEOUT})
    store = QdrantVectorStore(client=client or getClient(), collection_name=config.COLLECTION_NAME, embedding=embeddings)

    return store.similarity_search(query, k=k)

def formatContext(documents):
    if not documents:
        return t('noContext')

    return '\n\n---\n\n'.join(f"[{t('sourceLabel')}: {d.metadata.get('source', t('unknownSource'))}]\n{d.page_content}" for d in documents)

def getSources(documents):
    return list(dict.fromkeys(d.metadata.get('source', t('unknownSource')) for d in documents))
