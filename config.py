import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent
CORPUS_DIR = BASE_DIR / 'corpus'
QDRANT_DIR = BASE_DIR / 'qdrantDb'
SUPPORTED_LANGUAGES = ('en-US', 'es-ES')
LANGUAGE_NAMES = {'en-US': 'English (US)', 'es-ES': 'Spanish (Spain)'}
DEFAULT_LANGUAGE = 'en-US'

def _setting(name):
    value = os.environ.get(name, '').strip()
    if value:
        return value

    try:
        import streamlit as st
        return str(st.secrets.get(name, '')).strip()
    except Exception:
        return ''

def _language(value):
    return value if value in SUPPORTED_LANGUAGES else DEFAULT_LANGUAGE

LANGUAGE = _language(_setting('LANGUAGE'))
GOOGLE_API_KEY = _setting('GOOGLE_API_KEY') or None
QDRANT_URL = _setting('QDRANT_URL') or None
QDRANT_API_KEY = _setting('QDRANT_API_KEY') or None
COLLECTION_NAME = 'speclab'
EMBEDDING_MODEL = 'gemini-embedding-001'
MODELS = ['gemini-3.6-flash', 'gemini-flash-lite-latest']
TEMPERATURE = 0.2
LLM_TIMEOUT = 60
EMBEDDING_TIMEOUT = 30
CALL_LIMIT = 90
SEARCH_K = 3
BATCH_SIZE = 16
EMBED_TOKENS_PER_MINUTE = 25000
USE_CASE_PREFIX = 'CU'
STORY_PREFIX = 'HU'
