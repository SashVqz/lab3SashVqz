# Database fundamentals and selection

| Field | Information |
|---|---|
| Category | Persistence and technology selection |
| Scope | Applications, services, data and AI systems |
| Reference | General principles; capabilities depend on the engine and version |
| Review date | November 4, 2026 |

## 1. Definition and characteristics

A **database is an organized collection of information**. A **database management system** is the software that stores it, queries it and controls access to it.

**Persistence** keeps information beyond the execution of a process. The **data model** determines how that information is represented and related. Choosing a database system and designing the model are different decisions.

A **transaction** groups operations with defined guarantees. ACID stands for atomicity, consistency, isolation and durability; its exact behavior depends on the engine and its configuration. Isolation determines how concurrent operations interact. [Isolation in PostgreSQL](https://www.postgresql.org/docs/current/transaction-iso.html).

## 2. Capabilities and role in a solution

The models serve different needs and are not always mutually exclusive categories.

| Model | Representation and typical role |
|---|---|
| Relational | Tables, relationships and constraints; suited to connected information and transactional operations. |
| Document | Documents with nested structure; groups data that is queried together. |
| Key-value | Access through a key; useful for direct lookups and certain temporary state. |
| Vector | Vectors and metadata; similarity-based retrieval. |

A single system can combine capabilities. Adding several database systems adds synchronization and operational work; there must be a concrete need that justifies it.

## 3. Selection criteria and limitations

The choice should start from the data and the operations, not from a product's popularity.

| Question | Implication |
|---|---|
| Which queries and updates are frequent? | Guides the model and the indexes. |
| Which relationships must remain valid? | Determines constraints and integrity mechanisms. |
| How much concurrency and growth is expected? | Shapes deployment, connections and capacity. |
| How much data loss or downtime is acceptable? | Defines recovery and backups. |
| Is a shared server needed? | Allows comparing embedded and client-server engines. |

SQLite can simplify local storage; its fit must be checked against write concurrency and the access pattern. [Official SQLite criteria](https://www.sqlite.org/whentouse.html).

Document flexibility does not remove the need for design: MongoDB lets you define structure validation. [Data modeling in MongoDB](https://www.mongodb.com/docs/manual/data-modeling/).

## 4. Standards, conventions and tools

References should distinguish the language, the guarantees and the project's own agreements:

- SQL for systems that implement it, with each engine's specifics.
- Constraints and transactions documented by the database system.
- Conventions for names, units, identifiers and dates.
- Versioned migrations or schema evolution.
- Access, retention and recovery policies defined by the project.

There is no single style guide that applies to every data model.

## 5. Best practices

The following recommendations of this corpus reduce integrity and operational problems:

- Design from real queries, relationships and rules.
- Define stable identifiers and verifiable constraints.
- Validate input and use parameterized queries where appropriate.
- Add indexes based on measurements; they also take space and make writes more expensive.
- Test restores, not only backups.
- Apply least privilege and keep administrative credentials separate.
- Avoid duplicating data without defining its source and update mechanism.

An **index** is an auxiliary structure that speeds up certain queries; it does not improve every operation.

## 6. Integration with other technologies

A **driver** is a library that communicates with the database system. An **ORM** maps code objects to persistent structures; it does not replace design or guarantee efficient queries.

The integration must define connections, transactions, errors and formats. For training datasets or large files, it should be assessed whether to store the content as files or objects and keep only their metadata in the database.

## 7. Decisions for the technical document

A persistence **technical decision** must identify the data, model, database system, version, access, constraints, indexes, recovery and expected growth.

If a file or local storage is enough, a server should not be imposed. The comparisons are a synthesis of this corpus; the specific guarantees must be verified in the selected product's documentation and left pending when requirements are missing.
