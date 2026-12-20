# Qdrant

| Field | Information |
|---|---|
| Category | Vector search and storage engine |
| Scope | Semantic retrieval, recommendation and RAG |
| Reference | Official documentation; verify version, client and deployment type |
| Review date | November 4, 2026 |

## 1. Definition and characteristics

**Qdrant is an engine that stores vector representations and retrieves information through similarity and filters**. A point represents a record with an identifier, vectors and, where applicable, associated attributes.

A **collection** groups points with a defined configuration. The **payload** holds metadata, such as origin, category or permissions. Dimension, metric and the representations used must be configured consistently. [Qdrant collections](https://qdrant.tech/documentation/manage-data/collections/).

An **embedding** is a numerical representation produced by a model. Closeness between embeddings expresses similarity according to that model; it does not verify the truth or the authorization of the content.

## 2. Capabilities and role in a solution

Qdrant can provide a specialized retrieval service.

| Need | Possible role |
|---|---|
| Search | Find items close to a query vector. |
| Filtering | Restrict results through attributes. |
| Recommendation | Retrieve items similar to references. |
| RAG | Provide content to build a generator's context. |

Filters and payload indexes can affect efficiency and results. The vector index and the attribute indexes solve different needs. [Metadata filtering](https://qdrant.tech/course/beginners/module-2/payload-filtering/).

## 3. Selection criteria and limitations

These guidelines are recommendations of this corpus:

- Evaluate it when vector search with filters and a defined service operation are needed.
- Compare self-hosted and managed deployment based on resources, security and maintenance.
- Compare quality, latency and cost with ChromaDB or other alternatives using representative data.
- Consider an extension of the existing database system if it avoids another service without breaking requirements.

No product is universally superior. Size, dimension, filters and concurrency must be measured. Changing the embedding model may require recomputing representations even if it keeps the dimension. A vector database does not replace all the transactions and queries of a business database.

## 4. Conventions and tools

Conventions must keep data and queries consistent:

- Identifiers and payload schema.
- Embedding model, revision and preprocessing.
- Metric and configuration per vector representation.
- Client and API compatible with the server.
- Update, deletion and recovery policies.

The **retrieval unit** is the content returned as a result. It can be a whole document if it fits in the models used and is thematically coherent. Splitting every document into chunks is not mandatory.

## 5. Best practices

These recommendations aim to control results and exposure:

- Keep queries and documents in compatible vector spaces.
- Keep retrievable content or references and verifiable provenance.
- Index attributes frequently used for filtering where appropriate.
- Remove outdated records and verify updates.
- Evaluate retrieval with known queries and relevant results.
- Enforce permissions from a trusted component before handing information to the user or the generator.
- Configure authentication, encryption and network access according to the deployment.

A self-hosted installation and the managed service do not necessarily have the same security defaults. An instance must not be exposed on the assumption that it is protected. [Qdrant security](https://qdrant.tech/documentation/security/).

## 6. Integration and operation

A **snapshot** is a copy of the state that can be used in recovery procedures. Its scope depends on the deployment type and the components included; the restore must be tested. [Snapshots](https://qdrant.tech/documentation/operations/snapshots/).

The application coordinates indexing, embeddings, search and generation. It must specify credentials, timeouts, backups and resources. Qdrant does not require agents and does not decide when to query: that policy belongs to the code or the designed flow.

## 7. Decisions for the technical document

A **technical decision** must justify the engine and specify the deployment, versions, collections, embeddings, filters, permissions and evaluation.

Updates, deletion, restore and expected capacity will also be defined. The official sources describe mechanisms; choosing it over other engines is a recommendation that needs evidence of quality and cost for the specific solution.
