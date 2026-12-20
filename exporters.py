import csv
import io
from i18n import statusLabel, t

def prdToMarkdown(prd):
    parts = [f"# {t('prdTitle')}", f"## 1. {t('introduction')}", prd.introduction.strip(), f"## 2. {t('objectives')}", _bulletList(prd.objectives), f"## 3. {t('useCases')}"]
    if prd.useCases:
        header = f"| {t('colId')} | {t('colName')} | {t('colActor')} | {t('colDescription')} |\n|---|---|---|---|\n"
        parts.append(header + '\n'.join(f'| {_cell(u.identifier)} | {_cell(u.name)} | {_cell(u.actor)} | {_cell(u.description)} |' for u in prd.useCases))
    else:
        parts.append(t('noUseCases'))

    parts.append(f"## 4. {t('userStories')}")
    if not prd.userStories:
        parts.append(t('noUserStories'))
    for story in prd.userStories:
        parts.append(f"### {story.identifier}. {story.title}\n\n**{t('useCaseLabel')}:** {story.useCase}\n\n{story.statement.strip()}\n\n"
                    f"**{t('acceptanceCriteria')}:**\n\n{_bulletList(story.acceptanceCriteria)}")

    return '\n\n'.join(parts) + '\n'

def technicalDocToMarkdown(document):
    parts = [f"# {t('techDocTitle')}", f"## 1. {t('contextConstraints')}", document.contextConstraints.strip(), f"## 2. {t('technologies')}"]
    if document.technologies:
        header = f"| {t('colTechnology')} | {t('colRole')} | {t('colJustification')} | {t('colStatus')} |\n|---|---|---|---|\n"
        parts.append(header + '\n'.join(f'| {_cell(x.name)} | {_cell(x.role)} | {_cell(x.justification)} | {statusLabel(x.status)} |' for x in document.technologies))
    else:
        parts.append(t('noTechnologies'))

    parts += [f"## 3. {t('organizationIntegration')}", document.organizationIntegration.strip(),
                f"## 4. {t('developmentRules')}", _bulletList(document.developmentRules),
                f"## 5. {t('sources')}", _bulletList([f'`{s.source}`: {s.usage}' for s in document.sources]),
                f"## 6. {t('pendingDecisions')}", _bulletList(document.pendingDecisions)]

    return '\n\n'.join(parts) + '\n'

def storiesToCsv(prd):
    output = io.StringIO()
    writer = csv.writer(output, lineterminator='\n')
    writer.writerow(['Summary', 'Issue Type', 'Description', 'Labels'])
    for story in prd.userStories:
        criteria = '\n'.join(f'* {c}' for c in story.acceptanceCriteria)
        description = f"{story.statement.strip()}\n\n{t('useCaseLabel')}: {story.useCase}\n\n{t('acceptanceCriteria')}:\n{criteria}"
        label = '_'.join(story.useCase.split())
        writer.writerow([f'{story.identifier} {story.title}', 'Story', description, label])

    return output.getvalue()

def _bulletList(items):
    if not items:
        return t('noItems')

    return '\n'.join(f'- {item}' for item in items)

def _cell(text):
    return ' '.join(text.split()).replace('|', '\\|')
