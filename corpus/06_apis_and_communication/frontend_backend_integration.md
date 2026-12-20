# Frontend and backend integration

| Field | Information |
|---|---|
| Category | Communication between interface and services |
| Scope | Web applications, dashboards and assistants with an interface |
| Reference | HTTP, API contracts and browser policies |
| Review date | November 5, 2026 |

## 1. Definition and characteristics

The **frontend is the component that presents information and handles user interaction**. The **backend is the component that runs server operations, applies rules and controls access to resources**.

Their **integration** defines how they exchange requests, results, identity and errors. They can be deployed together or separately and use different languages.

An **API contract** specifies the shared operations, data and responses. It must include validation, errors and compatibility, not only the success case. The contract does not have to mirror the server's internal tables or objects.

## 2. Capabilities and role in a solution

The integration makes server capabilities available through an understandable interface.

| Need | Shared responsibility |
|---|---|
| Querying data | Request, filtering, display and refresh. |
| Modifying information | Validation, permissions, confirmation and errors. |
| Running jobs | Start, identification, tracking and results. |
| Conversation | Sending messages and receiving answers or status. |

Interface validation improves the experience; the server must repeat the checks needed for integrity and security. Hiding an option does not prevent an operation from being invoked. [REST security, OWASP](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html).

## 3. Design criteria and limitations

The following guidelines are recommendations of this corpus:

- Keep the integration simple when an application renders pages and processes its own forms.
- Separate the interface and the API when there are clients, teams or deployments that justify it.
- Define which data must be refreshed and how often.
- Consider polling or continuous communication based on the required latency and load.

A **web origin** combines scheme, host name and port. CORS is a browser mechanism that controls access to certain responses across origins. It does not authenticate users and does not by itself block clients outside the browser. Requests with credentials require a compatible configuration; they must not be solved by opening all origins indiscriminately. [CORS guide](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS).

## 4. Standards, conventions and tools

Agreements must make requests and results predictable:

- HTTP semantics and an OpenAPI contract if adopted.
- Formats for data, dates, units and identifiers.
- Error responses, pagination and sorting.
- Policy for authentication, cookies and allowed origins.
- Versioning and client compatibility.
- Tools for contract tests and end-to-end flows.

Choosing a client library does not replace these agreements. A type declared in TypeScript does not automatically check the data received.

## 5. Best practices

These recommendations reduce coordination failures:

- Show distinct loading, empty and error states.
- Prevent an older response from overwriting a more recent query.
- Define cancellation, timeouts and retries.
- Do not automatically repeat operations with side effects without controlling duplicates.
- Keep secrets private on the server and limit the information sent to the browser.
- Coordinate cache updates after modifying data.
- Test session expiration, disconnection and partial responses.

The **Fetch API** lets JavaScript make requests. An HTTP error response does not necessarily reject its promise: the status must be checked. Cancelling the client's wait does not prove that the server cancelled the operation either. [Using Fetch](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch).

## 6. Identity, jobs and deployment

**Authorization** decides which actions an identity can perform on a resource. It must be enforced on the server for every protected operation. If credentials sent automatically by the browser are used, protections against forged requests must be evaluated.

An **asynchronous job** continues outside the immediate request-response cycle. It may require an identifier, status, result and recovery policy. The interface must distinguish accepting the job from completing it successfully.

The deployment must define public addresses, internal communication, encryption and per-environment configuration. None of these aspects can be inferred from the interface framework alone.

## 7. Decisions for the technical document

A **technical decision** must describe contracts, identity, limits, interface states, errors, refresh and compatibility.

Origins, credentials, long-running jobs and integration tests will be specified. The browser capabilities and controls are backed by the linked sources; organizational preferences are recommendations of this corpus that must respond to real requirements.
