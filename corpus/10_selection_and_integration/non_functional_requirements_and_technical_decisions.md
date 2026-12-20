# Non-functional requirements and technical decisions

| Field | Information |
|---|---|
| Category | Technology selection and system quality |
| Scope | Applications, automation, data and AI systems |
| Reference | Quality criteria, service objectives and decision records |
| Review date | November 4, 2026 |

## 1. Definition and characteristics

A **non-functional requirement is a quality condition or a constraint under which a solution must operate**. It can refer to performance, availability, security, accessibility, maintainability, cost or runtime environment.

A **technical decision** is a choice about how the system is built or operates. It must link needs with alternatives and consequences. An **architecture decision record, or ADR**, documents the context, decision and consequences of a relevant choice. [AWS ADR process](https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/adr-process.html).

Non-functional requirements do not replace functional ones: knowing what the system must do is still necessary to choose technologies.

## 2. Capabilities and role in a solution

These requirements make it possible to compare options with verifiable criteria, instead of picking a technology stack out of habit.

| Dimension | What must be specified |
|---|---|
| Performance | Operation, volume, concurrency and acceptable time. |
| Availability and recovery | Acceptable downtime and tolerable data loss. |
| Security | Actors, resources and required controls. |
| Maintainability | Owners, tests and foreseeable changes. |
| Cost | Resources, services and operational effort. |
| Accessibility | Users, interactions and verification criteria. |
| Reproducibility | Data, versions, parameters and execution conditions. |

The balance between quality, cost and operation appears in frameworks such as [Microsoft Well-Architected](https://learn.microsoft.com/en-us/azure/well-architected/pillars). Its categories can guide the analysis without requiring the use of Azure.

## 3. Selection criteria and limitations

Requirements must express a need and the conditions under which it will be verified. Words like "fast", "secure" or "scalable" are not enough on their own.

A **service level indicator** is an observed measurement; a **service level objective** sets the desired level for that measurement. The population, period and calculation method must be defined. [Google SRE service level objectives](https://sre.google/sre-book/service-level-objectives/).

As an example of how to phrase one, a maximum time can be agreed for a percentage of requests under a given load. The figures must come from needs and tests; they must not be invented to fill in the document.

For AI models, execution time and cost must be distinguished from predictive quality or the usefulness of the answers. Available infrastructure does not guarantee a suitable model.

## 4. References and conventions

Conventions help turn needs into acceptance criteria:

- Service level indicators and objectives when there is an ongoing service.
- ADRs for relevant, reviewable decisions.
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/) when web accessibility criteria are defined.
- Security guides applicable to the context.
- Suitable metrics and evaluation sets when models are involved.

Not every reference is mandatory for every system. It must be stated what is adopted, its scope and how it will be verified.

## 5. Best practices

These recommendations of this corpus keep the selection proportionate:

- Separate obligations, preferences and recommendations.
- Identify who needs each requirement and what the impact of not meeting it would be.
- Prioritize requirements before comparing products.
- Document alternatives and costs, including operational and learning costs.
- Test the assumptions that could invalidate a choice.
- Avoid services, databases or distributed architectures without a concrete need.
- Record contradictions and open questions instead of resolving them with hidden assumptions.

A **design trade-off** is a choice that improves one aspect at the expense of another. More redundancy can increase costs; higher precision can increase computation time. The decision must make those consequences visible.

## 6. Integration with the technical design

**Traceability** links requirements, decisions and evidence. Each selected technology must justify which need it satisfies and how it will integrate with the others.

A requirement for local access, limited resources or confidentiality can constrain models, storage and providers. Compatibility between components must be checked for specific versions and editions; an abstract comparison is not enough.

## 7. Decisions for the technical document

The document must record the requirement, priority, acceptance criterion, chosen alternative, justification, limitations and expected evidence.

If information is missing, it will note which data is needed and which decision depends on it. The selection criteria in this document are a synthesis of this corpus; the frameworks and standards cited apply within their scope and do not replace analysis of the problem.
