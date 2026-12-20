# Vector database fundamentals and selection

| Field | Information |
|---|---|
| Category | Search and retrieval |
| Scope | Similarity, recommendation and semantic retrieval |
| Reference | General principles; capabilities depend on product and version |
| Review date | November 4, 2026 |

## 1. Definition and characteristics

A **vector database is a system that stores vectors and retrieves records according to a similarity or distance measure**. This capability can also be offered as an extension of another database system.

An **embedding** is a numerical representation produced by a model to relate items in a vector space. It can represent text, images or other data. **Metadata** are associated attributes, such as provenance, date or permissions. [Qdrant fundamentals](https://qdrant.tech/documentation/overview/).

Similarity represents closeness according to the model and the metric; it does not prove that content is correct or relevant to a specific decision.

## 2. Capabilities and role in a solution

Vector retrieval can find information whose meaning is close to a query even if it does not share its words.

| Need | Possible contribution |
|---|---|
| Semantic search | Retrieve content by similarity of meaning. |
| Recommendation | Find items close to a reference. |
| RAG | Select information to give context to a generated answer. |
| Multimodal similarity | Relate data when the model represents the required modalities. |

It does not automatically replace a transactional database, an exact query or a lookup by identifier. A system can combine these mechanisms.

## 3. Selection criteria and limitations

The selection must consider quality, volume, filters, concurrency and operation. This comparison is guidance from this corpus, not an absolute ranking:

| Option | When to evaluate it |
|---|---|
| ChromaDB | Retrieval integration and experimentation; check the deployment type and operational requirements. |
| Qdrant | Specialized service with vector search and filters; evaluate deployment and administration. |
| PostgreSQL with pgvector | Integrating vectors with data already managed in PostgreSQL. |
| Exact or full-text search | When identifiers, precise terms or a corpus that does not need semantic similarity dominate. |

The capabilities are described in [Chroma](https://docs.trychroma.com/docs/overview/introduction), [Qdrant](https://qdrant.tech/documentation/overview/) and [pgvector](https://github.com/pgvector/pgvector). The choice must be checked with representative data.

**Approximate search** reduces the cost of finding neighbors at the price of possibly missing results. The number of results requested does not guarantee relevance. Changing the embedding model may require recomputing the index, even if it keeps the same dimension.

## 4. Standards, conventions and tools

There is no universal contract that makes all engines interchangeable. The following must be declared:

- Embedding model, revision and preprocessing.
- Dimension, metric and normalization, where applicable.
- Metadata schema and stable identifiers.
- Update, deletion and rebuild policy.
- Evaluation queries and quality criteria.

Content units must fit within the embedding model's limit. A maximum number of words is not the same as a maximum number of tokens.

## 5. Best practices

These recommendations keep retrieval evaluable:

- Generate queries and documents with compatible representations.
- Keep text, identifier and provenance to interpret the results.
- Apply access restrictions before handing content to the generator.
- Compare results against known questions and relevant documents.
- Avoid universal similarity thresholds: they depend on the model, metric and data.
- Detect changes and deleted documents so outdated information is not retrieved.

The **retrieval unit** is the content returned as a result. It can be a whole document if its size and coherence allow it; chunking is a decision, not an obligation.

## 6. Integration with other technologies

**Indexing** prepares representations and records; **querying** searches among them. They are distinct processes and can run at different frequencies.

The application decides when to retrieve, which filters to apply and how to use the results. The vector database does not decide by itself which sources are reliable, nor does it write the final answer.

## 7. Decisions for the technical document

A **technical decision** must justify the need for similarity and specify the engine, deployment, embeddings, retrieval unit, metadata, filters, updates and evaluation.

Memory, storage, latency and external costs will also be estimated. If a simpler search meets the requirements, it must be kept as an alternative. The selection recommendations are a synthesis of this corpus backed by the linked official capabilities.
