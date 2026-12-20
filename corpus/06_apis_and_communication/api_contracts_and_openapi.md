# API contracts and OpenAPI

| Field | Information |
|---|---|
| Category | APIs and communication |
| Scope | Integration of applications, services and tools |
| Reference | OpenAPI; specification version compatible with the tools |
| Review date | November 5, 2026 |

## 1. Definition and characteristics

An API contract is the description of the operations and exchange rules that a service offers to its consumers. It defines inputs, outputs, errors, authentication and expected behavior. It lets implementations coordinate without depending on each other's internal details.

OpenAPI is a specification for describing HTTP APIs through a machine-readable document, usually in YAML or JSON. It can represent paths, operations, parameters, schemas and security requirements. The [official specification](https://spec.openapis.org/oas/v3.2.1.html) defines its structure; describing a requirement is not the same as implementing it or checking it automatically.

## 2. Capabilities and role in a solution

The contract serves as a shared reference between those who build a service and those who consume it. It applies to web interfaces, mobile applications, data processes, inference services and external systems.

Tools can generate documentation, clients, mock servers and validations from OpenAPI. These outputs reduce repetitive work, but they require review. A generated client does not prove that the server respects the business rules or that every error case is covered.

## 3. Selection criteria and limitations

OpenAPI is especially useful when several consumers need a verifiable description of an HTTP API. It can be written before implementing the service or generated from its code; in both approaches, documentation and implementation must be kept from drifting apart.

It does not replace the explanation of processes, detailed permissions, transactional guarantees or architecture decisions. Asynchronous exchanges and messaging protocols may require additional contracts. Declaring types is not enough either: what matters is what each field means and when it can change.

## 4. Standards, conventions and tools

The project must set the references it will apply and check their compatibility:

- A specific OpenAPI version and compatible tools.
- HTTP semantics, according to RFC 9110.
- JSON Schema and the supported dialect where applicable.
- Error format, for example Problem Details, RFC 9457.
- Conventions for names, operation identifiers and versioning.

JSON Schema is a vocabulary for describing and validating JSON structures. Its relationship with OpenAPI depends on the version and dialect used; see the [official introduction to JSON Schema](https://json-schema.org/overview/what-is-jsonschema). Rules must not be carried over between versions without checking them.

## 5. Best practices

The contract must document required fields, missing values, limits, pagination, filters and relevant error responses. For long-running jobs, it is advisable to distinguish accepting a request from completing the process. Documentation examples must avoid personal data and real credentials.

Compatibility must be assessed from the consumers' point of view. Removing a field, making it required or changing its meaning can break an integration; even adding values to an enumeration can affect strict clients. Changes must be reviewed and real behavior checked through contract tests.

## 6. Integration with other technologies

Frameworks such as FastAPI, or tools for Django and Node.js, can produce or consume OpenAPI descriptions. TypeScript interfaces can take advantage of generated clients, but static types do not by themselves validate data received at runtime.

The declared authentication must match the service's controls. Authorization over each resource requires specific implementation and testing, even if it cannot be fully expressed in the document.

## 7. Decisions for the technical document

The proposal must identify consumers, operations, schemas, errors and identity mechanisms. It will also set the OpenAPI version, the primary source of the contract, publication, validation and change policy. Generating clients or documentation will be justified by the number of integrations and the need to keep them consistent.
