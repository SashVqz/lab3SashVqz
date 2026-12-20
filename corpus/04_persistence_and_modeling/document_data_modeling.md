# Document data modeling

| Field | Information |
|---|---|
| Category | Persistence and modeling |
| Scope | Semi-structured information, catalogs, applications and data processes |
| Reference | Modeling principles; MongoDB as the reference implementation |
| Review date | November 5, 2026 |

## 1. Definition and characteristics

Document modeling is the design of data structures organized as documents with fields, nested objects and collections. A database document is a structure of information; it does not have to represent a text file or a PDF.

A flexible schema allows variation between documents, but types, required fields, relationships and evolution rules still need to be defined. The model must serve the expected operations and the guarantees of the selected database system.

## 2. Capabilities and role in a solution

This kind of modeling can represent entities with variable attributes, aggregates of information and hierarchical structures. It applies to heterogeneous catalogs, configurations, experiment results, profiles or process records.

Embedding means storing related information inside the same document. Referencing means storing an identifier that locates another document. The choice depends on joint access, growth, reuse and update frequency. MongoDB covers these criteria in its [modeling best practices](https://www.mongodb.com/docs/manual/data-modeling/best-practices/).

## 3. Selection criteria and limitations

Document design is a good fit when nested structures reflect how the information is queried and modified. It does not remove relationships: it changes how they are represented and maintained.

| Situation | Design direction |
|---|---|
| Small data that is read and changed together | Consider embedding |
| Information shared by many entities | Consider references |
| Lists that grow without bound | Split into documents and control queries |
| Copies of data to speed up reads | Define updates and tolerance for staleness |

Extensive relationships, cross-entity constraints and changing queries may favor a relational design. The absence of frequent joins is not enough to justify a document database.

## 4. Standards, conventions and tools

The data contract must be explicit, even if the database system accepts heterogeneous structures. Common references are:

- Consistent conventions for fields, identifiers and dates.
- JSON Schema or the database system's validation mechanism.
- Schema versioning and document migrations.
- A catalog of indexes and representative queries.
- Policies for retention, deletion and handling of missing fields.

A specific implementation may support only part of a standard or introduce differences. The [MongoDB schema validation](https://www.mongodb.com/docs/manual/core/schema-validation/) mechanism, or that of the selected database system, must be verified.

## 5. Best practices

Design must start from queries, writes and consistency rules, as well as from the domain structure. It is advisable to estimate sizes, cardinalities and growth; avoid unbounded arrays; and justify every duplication of information.

Atomicity is the property by which an operation is applied completely or not at all. Its scope depends on the database system. In MongoDB, writes to a single document are atomic, and multi-document transactions exist with specific costs and conditions; see the [transactions documentation](https://www.mongodb.com/docs/manual/core/transactions/). This capability must not be generalized to all document databases.

## 6. Integration with other technologies

Applications can validate structures with libraries and models, but they must coordinate those rules with persistence validation. An API format does not have to match the stored document: separating both contracts makes changes easier and avoids exposing internal fields.

## 7. Decisions for the technical document

The proposal must identify the main documents, essential fields, references, embeddings, indexes and queries. It must justify the boundaries of each document and how rules across entities are preserved. It will include expected growth, version compatibility, migration, duplication and consistency requirements, without assuming that flexibility means the absence of design.
