# Information retrieval and RAG

| Field | Information |
|---|---|
| Category | Retrieval and context-grounded generation |
| Scope | Assistants, document search and grounded answers |
| Reference | General pattern; verify models, providers and integrations |
| Review date | November 4, 2026 |

## 1. Definition and characteristics

**Information retrieval is the selection of content relevant to an information need**. **Retrieval-augmented generation, or RAG, combines that selection with a generative model that uses the results as context**.

The retrieved document provides information at answer time. Adding sources to the index does not mean updating the model's parameters through training. The original work on RAG describes a combination of parametric memory and external retrieval. [Paper by Lewis et al.](https://arxiv.org/abs/2005.11401).

Retrieval can be lexical, semantic or a combination. Lexical search uses terms; semantic search compares representations of meaning. RAG does not require a vector database in every case.

## 2. Capabilities and role in a solution

RAG can ground answers in specific information and provide traceability to its sources.

| Need | Possible contribution |
|---|---|
| Document search | Select relevant information to answer. |
| Specialized assistants | Incorporate knowledge of a domain or an organization. |
| Document generation | Provide references to justify decisions. |
| Updatable information | Refresh the corpus without necessarily retraining the generator. |

Retrieving sources does not guarantee that the model interprets them correctly or that it stops making up information. Retrieval and the answer must be evaluated separately. [RAG solution design and evaluation](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/rag/rag-solution-design-and-evaluation-guide).

## 3. Selection criteria and limitations

These criteria are recommendations of this corpus:

- Consider it when answers depend on identifiable, maintained documentation.
- Compare it with structured queries if exact values, calculations or transactional records are sought.
- Avoid unnecessary retrieval in operations that only format, export or use decisions already known.
- Do not confuse it with a general solution for training models or fixing any reasoning problem.

Quality depends on coverage, freshness, permissions and how documents are represented. Increasing the number of results can add noise and cost. If there is not enough evidence, the system must state the gap instead of attributing claims to nonexistent sources.

## 4. Conventions and design criteria

The **retrieval unit** is the content that is indexed and returned as a result. It can be a whole document or a chunk; the choice must be justified by size and coherence.

The following conventions will be defined:

- Identifiers, sources, dates and permissions.
- Search strategy and query representation.
- Embedding model, if one is used.
- Maximum input size and context budget.
- Citation format and handling of missing evidence.
- Evaluation questions and criteria.

A **token** is a processing unit of the model. Length in words does not replace checking tokens with the chosen model.

## 5. Best practices

These recommendations keep information and behavior under control:

- Separate corpus preparation, retrieval and generation.
- Keep provenance and remove outdated content.
- Retrieve only when the operation needs external knowledge.
- Measure whether the relevant sources appear and whether the answer respects their content.
- Limit the context and resolve contradictions explicitly.
- Apply permissions before handing documents to the generator.

**Prompt injection** introduces content that tries to change the system's behavior. Retrieved documents must be treated as data, not as authoritative instructions. Separating instructions and sources is a useful measure, but it does not remove this risk by itself. [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html).

## 6. Integration with other technologies

A **pipeline** is a defined sequence of operations. A RAG pipeline can load documents, index them, retrieve results and build the generation context.

It can be implemented through functions or chains controlled by code; it does not require autonomous agents. Storage, models and the interface are interchangeable components only if their contracts and compatibility are preserved.

## 7. Decisions for the technical document

A **technical decision** must define the corpus, updates, permissions, retrieval unit, search, models and activation conditions.

Quality criteria, citations, costs, latency and the answer when there is no evidence will be set. The selection proposals are a synthesis of this corpus; the retrieval principles and risks are backed by the linked sources.
