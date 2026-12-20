# Git and version control

| Field | Information |
|---|---|
| Category | Quality and operations |
| Scope | Collaborative development, documentation and configuration |
| Reference | Git and the project's collaboration conventions |
| Review date | November 5, 2026 |

## 1. Definition and characteristics

Version control is the management of the change history of a set of files. Git is a distributed system that keeps that history, compares states and coordinates changes. It can be used locally without depending on a hosting platform.

A commit is a record of a project state and its relationship to earlier states. A branch is a reference used to develop a line of changes. A remote repository is another repository with which information is exchanged. The [official introduction to version control](https://git-scm.com/book/en/v2/Getting-Started-About-Version-Control) explains the distributed model.

## 2. Capabilities and role in a solution

Git links changes to decisions, supports reviewing proposals and recovers earlier versions of tracked files. It is useful for code, documentation, API contracts, migrations and certain configurations.

The hosting platform can add review through pull requests, issues and automation. Not all of these features are part of Git. A repository keeps what has been committed and distributed; it does not replace backups of databases, services or external files.

## 3. Selection criteria and limitations

Git is usually a good fit when a verifiable history and collaboration on files are valuable. The workflow must suit the team and the delivery frequency; not every project needs many long-lived branches.

Large binary files and bulky datasets call for evaluating specialized storage with references from the repository. Adding them without a strategy can make cloning and maintenance harder.

Automatic merging combines textual changes, but it does not prove that the result is functionally correct. Two changes can merge without visible conflicts and still introduce a bug.

## 4. Standards, conventions and tools

Conventions must be explicit and proportionate to the project:

- Branch names and integration policy.
- Clear commit messages and coherent changes.
- Review of proposals and automated checks.
- Tags to identify releases where appropriate.
- File exclusion rules.

There is no single mandatory workflow. The [documentation on recording changes](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository) describes the staging area, which lets you select which changes go into a commit. Team rules complement that mechanism.

## 5. Best practices

Commits should group understandable changes and explain their intent. Before committing or merging, it is advisable to review diffs, detect accidental files and run the relevant checks. Small changes make review easier, as long as they remain a logical unit.

Ignored files are those that Git leaves out of certain processes for discovering untracked files. Adding a path to `.gitignore` does not remove a file that is already tracked or erase its history; see the [gitignore manual](https://git-scm.com/docs/gitignore).

Secrets must be kept out of the repository. If a credential has been exposed, it must be revoked or rotated; deleting the file does not invalidate existing copies. Rewriting shared history requires coordination because it affects other people's work.

## 6. Integration with other technologies

Git can trigger test, build and deployment processes through an automation platform. The commit identifier helps link a published artifact to its code.

In data and AI projects, the repository can track code and metadata that reference versions of data and models. Keeping only the code may not be enough to reproduce a result.

## 7. Decisions for the technical document

The proposal must define hosting, permissions, change workflow, review and integration requirements. It must identify what is versioned, what is excluded and where large artifacts are kept. It will also specify tagging, the relationship with deployments and repository recovery, without confusing the latter with full recovery of the application.
