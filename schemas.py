import re
from typing import Literal
from pydantic import BaseModel, Field, field_validator, model_validator
import config
from i18n import t

STORY_PATTERNS = {
    'en-US': re.compile(r'^\s*as\b.+\bi want\b.+\bso that\b.+', re.IGNORECASE | re.DOTALL),
    'es-ES': re.compile(r'^\s*como\b.+\bquiero\b.+\bpara\b.+', re.IGNORECASE | re.DOTALL),
}

STATUS_SYNONYMS = {
    'confirmed': 'confirmed', 'decided': 'confirmed', 'confirmada': 'confirmed', 'confirmado': 'confirmed', 'decidida': 'confirmed', 'decidido': 'confirmed',
    'proposed': 'proposed', 'recommended': 'proposed', 'propuesta': 'proposed', 'propuesto': 'proposed', 'recomendada': 'proposed', 'recomendado': 'proposed',
    'recomendacion': 'proposed', 'recomendación': 'proposed',
    'pending': 'pending', 'undecided': 'pending', 'pendiente': 'pending', 'por decidir': 'pending', 'sin decidir': 'pending',
}

def normalizeIdentifier(value, prefix):
    text = str(value).strip().upper()
    match = re.fullmatch(rf'{prefix}\s*[-_ ]?\s*0*(\d+)', text)
    if not match:
        raise ValueError(t('badIdFormat', value=value, prefix=prefix))

    return f'{prefix}-{int(match.group(1)):02d}'

def _requireText(value):
    text = str(value).strip()
    if not text:
        raise ValueError(t('emptyText'))

    return text

class Prd(BaseModel):
    class UseCase(BaseModel):
        identifier: str
        name: str
        actor: str
        description: str

        @field_validator('identifier', mode='before')
        @classmethod
        def _normalizeId(cls, value):
            return normalizeIdentifier(value, config.USE_CASE_PREFIX)

        @field_validator('name', 'actor', 'description')
        @classmethod
        def _notEmpty(cls, value):
            return _requireText(value)

    class UserStory(BaseModel):
        identifier: str
        title: str
        useCase: str = Field(description='Id of an existing use case')
        statement: str = Field(description=t('storyTemplate'))
        acceptanceCriteria: list[str] = Field(min_length=1)

        @field_validator('identifier', mode='before')
        @classmethod
        def _normalizeId(cls, value):
            return normalizeIdentifier(value, config.STORY_PREFIX)

        @field_validator('useCase', mode='before')
        @classmethod
        def _normalizeUseCase(cls, value):
            return normalizeIdentifier(value, config.USE_CASE_PREFIX)

        @field_validator('title')
        @classmethod
        def _notEmpty(cls, value):
            return _requireText(value)

        @field_validator('statement')
        @classmethod
        def _storyFormula(cls, value):
            text = _requireText(value)
            if not STORY_PATTERNS[config.LANGUAGE].match(text):
                raise ValueError(t('storyFormula'))

            return text

        @field_validator('acceptanceCriteria')
        @classmethod
        def _criteria(cls, values):
            criteria = [c.strip() for c in values if c and c.strip()]
            if not criteria:
                raise ValueError(t('noCriteria'))

            return criteria

    introduction: str
    objectives: list[str] = Field(min_length=1)
    useCases: list[UseCase] = Field(min_length=1)
    userStories: list[UserStory] = Field(min_length=1)

    @field_validator('introduction')
    @classmethod
    def _notEmpty(cls, value):
        return _requireText(value)

    @model_validator(mode='after')
    def _relations(self):
        useCaseIds = [u.identifier for u in self.useCases]
        storyIds = [s.identifier for s in self.userStories]
        errors = []
        if len(set(useCaseIds)) != len(useCaseIds):
            errors.append(t('repeatedUseCaseIds'))
        if len(set(storyIds)) != len(storyIds):
            errors.append(t('repeatedStoryIds'))
        orphans = [f'{s.identifier} → {s.useCase}' for s in self.userStories if s.useCase not in useCaseIds]
        if orphans:
            errors.append(t('orphanStories', stories=', '.join(orphans)))
        if errors:
            raise ValueError('; '.join(errors))

        return self

class TechnicalDocument(BaseModel):
    class SelectedTechnology(BaseModel):
        name: str
        role: str
        justification: str
        status: Literal['confirmed', 'proposed', 'pending'] = Field(description='confirmed: user decided; proposed: suggested; pending: undecided')

        @field_validator('status', mode='before')
        @classmethod
        def _normalizeStatus(cls, value):
            key = str(value).strip().lower()
            if key not in STATUS_SYNONYMS:
                raise ValueError(t('badStatus'))

            return STATUS_SYNONYMS[key]

        @field_validator('name', 'role', 'justification')
        @classmethod
        def _notEmpty(cls, value):
            return _requireText(value)

    class TechnicalSource(BaseModel):
        source: str = Field(description='Corpus path exactly as given')
        usage: str

    contextConstraints: str
    technologies: list[SelectedTechnology] = Field(min_length=1)
    organizationIntegration: str
    developmentRules: list[str]
    sources: list[TechnicalSource]
    pendingDecisions: list[str]

    @field_validator('contextConstraints', 'organizationIntegration')
    @classmethod
    def _notEmpty(cls, value):
        return _requireText(value)

    @model_validator(mode='after')
    def _retrievedSources(self, info):
        validSources = (info.context or {}).get('validSources')
        if validSources is not None:
            unknown = [s.source for s in self.sources if s.source not in set(validSources)]
            if unknown:
                raise ValueError(t('unknownSources', sources=', '.join(unknown)))

        return self

def summarizeErrors(error, maxErrors=5):
    lines = []
    for detail in error.errors()[:maxErrors]:
        path = '.'.join(str(p) for p in detail['loc']) or t('documentRoot')
        lines.append(f"{path}: {detail['msg'].removeprefix('Value error, ')}")

    return lines
