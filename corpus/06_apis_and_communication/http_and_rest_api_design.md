# HTTP and REST API design

| Field | Information |
|---|---|
| Category | APIs and communication |
| Scope | Services, applications and process integration |
| Reference | HTTP: RFC 9110; PATCH: RFC 5789; errors: RFC 9457 |
| Review date | November 4, 2026 |

## 1. Definition and characteristics

**HTTP is a communication protocol based on requests and responses**. An **HTTP API** lets other components use operations through that protocol. An **endpoint** combines an access address with a supported operation.

**REST is an architectural style for distributed systems**, with constraints such as client-server separation, interaction without session state on the server, caching and a uniform interface. Not every API that returns JSON meets all REST constraints. [Fielding's definition](https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm).

A **resource** is an identifiable entity; its representation is the data exchanged about it. A stateless request must carry the information needed to process it, without depending on a session conversation stored by the server.

## 2. Capabilities and role in a solution

An API connects interfaces, automations, data services and models without requiring them to share a programming language.

| Method | General semantics |
|---|---|
| GET | Request a representation without asking to modify the resource. |
| POST | Request processing defined by the resource. |
| PUT | Create or replace the state of the identified resource. |
| PATCH | Apply partial modifications according to a defined format. |
| DELETE | Request removal of the resource's association with its address. |

**Idempotency** means that repeating an operation has the same intended effect as performing it once. It does not require identical responses. PUT and DELETE are idempotent by definition; POST and PATCH are not necessarily so. [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) and [RFC 5789](https://www.rfc-editor.org/rfc/rfc5789.html).

## 3. Selection criteria and limitations

The following criteria are recommendations of this corpus:

- Use an API when separate components need an access contract.
- Consider HTTP for request-response interactions with widely compatible tooling.
- Compare other mechanisms if continuous communication, events or specialized transfer are required.
- Avoid a network boundary when a local call is enough.

A long-running job can be represented as a resource whose status is queried. A request should not be kept open indefinitely without analyzing timeouts and recovery.

## 4. Standards and conventions

References have different scopes: protocol rules must be respected; design agreements are documented as decisions.

- HTTP semantics: RFC 9110.
- Partial updates: RFC 5789.
- Structured errors: [Problem Details, RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html).
- Contract description: [OpenAPI](https://spec.openapis.org/oas/latest.html).
- Conventions for paths, pagination, filters and evolution: defined by the project.

OpenAPI is a format for describing operations and schemas. It does not by itself guarantee validation, security or full REST compliance.

## 5. Best practices

These recommendations help clients understand and use the contract:

- Name resources consistently and document non-obvious operations.
- Validate input and limit the size, rate and cost of requests.
- Distinguish client and server errors with consistent responses.
- Document pagination, sorting and behavior for empty lists.
- Design retries to avoid duplicate effects in sensitive operations.
- Plan for compatibility when fields or operations change.
- Avoid revealing internal stack traces or secrets in error messages.

Problem Details lets you communicate machine-readable errors without inventing an entirely new format. Its use must fit the needs of the contract. [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html).

## 6. Integration and security

**Authorization** determines whether a requester can perform an operation on a resource. It must be checked in the service, even if the client or the interface has already validated permissions.

The integration must define transport encryption, authentication, errors and limits. CORS is a browser mechanism for controlling certain cross-origin access; it does not replace authorization. [API security, OWASP](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html).

## 7. Decisions for the technical document

A **technical decision** must identify consumers, resources, methods, schemas, errors, permissions and compatibility.

Limits, retries, documentation and contract tests will also be specified. REST is an architectural option: it must not be imposed on components that do not need an API. The selection criteria are recommendations of this corpus backed by the linked standards.
