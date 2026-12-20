# ChromaDB

| Field | Information |
|---|---|
| Category | Vector storage and retrieval |
| Scope | Semantic search, experimentation and RAG systems |
| Reference | Chroma documentation; pin client, server and deployment type |
| Review date | November 4, 2026 |

## 1. Definition and characteristics

**ChromaDB, also called Chroma, is a system for storing and retrieving information through embeddings, documents and metadata**. An embedding is a numerical representation produced by a model; metadata describes attributes such as source, topic or date.

A **collection** groups queryable records. Each record can associate an identifier, a vector, content and attributes. Chroma lets you combine retrieval and filters, but it does not assess the truthfulness of the sources by itself. [Official introduction](https://docs.trychroma.com/docs/overview/introduction).

## 2. Capabilities and role in a solution

Chroma can provide a system's retrieval component without being responsible for generating its final answer.

| Need | Possible role |
|---|---|
| Semantic search | Find content close to a query. |
| RAG | Retrieve context for a generative model. |
| Filtering | Restrict records through the available attributes. |
| Experimentation | Compare representations and retrieval configurations. |

The `query` operation searches by similarity; `get` retrieves records without that ranking. If text is provided, an embedding function must be configured; precomputed vectors can also be sent. The query dimension must match the collection's, although that match does not guarantee semantic compatibility. [Query and get](https://docs.trychroma.com/docs/querying-collections/query-and-get).

## 3. Selection criteria and limitations

The deployment type must match the intended environment:

- Ephemeral client: tests whose data may be lost when they finish.
- Local persistent client: development and testing with on-disk storage.
- Service: access through clients to a server instance or a managed offering.

The documentation recommends a server-backed instance for production. Persisting files locally does not by itself solve concurrent access, security or recovery. [Chroma clients](https://docs.trychroma.com/reference/python/client).

As a criterion of this corpus, Chroma is worth evaluating when it makes the required retrieval easier to integrate. It should be compared with alternatives if specific operational guarantees, filters or scaling are needed. It should not be selected if an exact query is enough or if there is no search need.

## 4. Standards, conventions and tools

**Collection conventions** are the agreements needed for indexing and querying to be compatible. The following will be declared:

- Stable identifiers and a metadata schema.
- Embedding model, revision and configuration.
- Dimension, metric and relevant index parameters.
- Compatible client and server versions.
- Update and rebuild procedure.

Configuration and indexes depend on the deployment type. The [collections reference](https://docs.trychroma.com/docs/collections/configure) must be consulted, without assuming that every change can be made on an existing collection.

## 5. Best practices

These recommendations of this corpus aim to keep sources and records in sync:

- Separate indexing from ordinary queries.
- Keep provenance and date alongside the content.
- Avoid duplicates through identifiers and change detection.
- Update or delete records when their source changes.
- Verify persistence through restart and recovery.
- Evaluate representative questions before tuning results or thresholds.
- Enforce permissions from a trusted component; a filter sent freely by the client is not authorization.

A **retrieval unit** is the content associated with a result. It can be a whole Markdown file if it fits in the embedding model and stays thematically coherent. It must also fit, together with other results, in the generator's context.

## 6. Integration with other technologies

The **embedding function** turns inputs into vectors. It can use local resources or an external provider; cost, availability and data handling must be made explicit.

The application or an integration library coordinates embeddings, queries and the generative model. Chroma does not require agents, a specific framework or retrieval on every turn. Authentication, backups and access limits must be verified for the chosen version and deployment type.

## 7. Decisions for the technical document

A **technical decision** must specify the deployment type, versions, collection, embeddings, metadata, retrieval unit, filters and evaluation.

Updates, deletion, access, backups and behavior when there is not enough evidence will also be defined. The official references support the capabilities; whether each configuration is appropriate is a project decision backed by testing.
