# Technology combinations and integration criteria

| Field | Information |
|---|---|
| Category | Solution selection and architecture |
| Scope | Applications, automation, data and artificial intelligence |
| Reference | Component capabilities and contracts; validate versions |
| Review date | November 4, 2026 |

## 1. Definition and characteristics

A **technology combination is a set of tools with complementary responsibilities within a solution**. **Integration** defines how they exchange data, coordinate operations and handle errors.

A valid combination must satisfy the requirements and be operable by the team. The popularity of its components does not guarantee that their versions, licenses, resources or editions are compatible.

A **contract** establishes operations, formats and behaviors between components. It can be a local call, an API or a file exchange; separating responsibilities does not always require separating services.

## 2. Capabilities and role in a solution

The following combinations are illustrative examples from this corpus, not mandatory recipes:

| Need | Combination that could be evaluated |
|---|---|
| Local automation | Python and the standard library; additional storage only if needed. |
| Integrated web application | Django, templates and a compatible relational database system. |
| Separate interface and API | React or Vue, an API with FastAPI or Express, and justified persistence. |
| Document assistant | Generative model, retrieval, embeddings where appropriate, and ChromaDB or Qdrant. |
| Model training | Python, a specialized framework, data management, evaluation and suitable resources. |

The capabilities of [Django](https://docs.djangoproject.com/en/5.2/intro/overview/) and [FastAPI](https://fastapi.tiangolo.com/features/) illustrate integration alternatives. The table does not certify compatibility of any version, nor does it replace the specific choice of a training framework.

## 3. Selection criteria and limitations

Selection must start from the responsibilities needed:

- Identify operations, data and actors before proposing tools.
- Check whether an integrated solution avoids unnecessary coordination.
- Separate components when resources, security, change or deployment justify it.
- Compare experience, maintenance, cost and recovery capacity.
- Avoid duplicating databases, frameworks or languages without a concrete purpose.

An **operational dependency** is the need for another component to be available to complete an operation. Each added service introduces potential failures and costs, even if it reduces implementation work.

## 4. Conventions and references

Agreements must make the combination verifiable:

- A matrix of compatible versions, platforms and editions.
- Documented API contracts, for example with [OpenAPI](https://spec.openapis.org/oas/latest.html).
- Formats, units, identifiers and error policy.
- Conventions for configuration, secrets and updates.
- Records of relevant decisions with alternatives and consequences.

An **ADR** is an architecture decision record. It can document why a combination is chosen and under which conditions it should be revisited. [AWS ADR process](https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/adr-process.html).

## 5. Best practices

These recommendations of this corpus keep the integration proportionate:

- Assign a clear responsibility to each component.
- Choose a source of truth for each piece of data and define synchronization if there are copies.
- Test one representative operation end to end before expanding the solution.
- Define timeouts, retries and handling of incomplete results.
- Prevent an external failure from being interpreted as success.
- Measure the cost and latency of the combination, not only of each part.
- Keep alternatives when a dependency has not been evaluated enough.

**Idempotency** lets an operation be repeated without adding effects other than those originally intended. It must be designed in when retries could duplicate sensitive actions.

## 6. Data, models and retrieval

A **pipeline** is a defined processing sequence. It can combine local and external components without introducing an interface or API at each step.

In AI, training, inference and document retrieval must be distinguished. A vector database does not automatically train a neural network; an API server does not determine the quality of the model. RAG incorporates retrieved information into generation and requires evaluating that interaction. [Original RAG reference](https://arxiv.org/abs/2005.11401).

Resources, data privacy and the input limits of each model will be checked. The choice must acknowledge which capabilities still lack supporting evidence.

## 7. Decisions for the technical document

A **technical decision** must link requirement, component, responsibility, contract, version and justification.

Alternatives, costs, risks, tests and open questions will be documented. If a component does not respond to a need, it must be reconsidered. The combinations in this document are proposals of this corpus backed by documented capabilities, not universal recommendations for every project.
