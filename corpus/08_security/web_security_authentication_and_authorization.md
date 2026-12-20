# Web security, authentication and authorization

| Field | Information |
|---|---|
| Category | Application and service security |
| Scope | Web interfaces, APIs and access to information or processes |
| Reference | OWASP guides and the cited protocols; review against threats and environment |
| Review date | November 4, 2026 |

## 1. Definition and characteristics

**Application security is the set of measures that protects an application's data, operations and availability against unauthorized access or behavior**.

**Authentication** verifies a requester's identity. **Authorization** decides which operations they can perform on which resources. Being identified does not grant access to all information. Permissions must be checked on every protected operation. [Authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html) and [authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), OWASP.

A **threat** is a situation capable of causing harm; a **control** is a measure that reduces its likelihood or impact. Controls must be selected starting from concrete data, actors and operations.

## 2. Capabilities and role in a solution

Controls are distributed across the application, the infrastructure and identity providers.

| Need | Control to consider |
|---|---|
| Identify people or services | An appropriate authentication mechanism. |
| Restrict data and operations | Permissions per resource and action. |
| Protect communications | Transport encryption and connection validation. |
| Prevent abuse | Limits, monitoring and response to anomalous activity. |
| Diagnose incidents | Useful logs without secrets or unnecessary data. |

An assistant or model service also needs to control access to documents, results and execution resources. Hiding an option in the interface does not prevent the operation from being invoked directly.

## 3. Selection criteria and limitations

A **session** maintains the link between interactions and an authenticated identity. A **token** is a piece of data used as a credential or as a representation of an access grant.

The choice between sessions, tokens or delegated identity depends on clients, infrastructure, revocation and exposure. JWT is a token format; it does not imply that the content is encrypted, nor does it replace validating the issuer, audience and expiration.

**OAuth 2.0** allows delegating authorization. **OpenID Connect** adds an identity layer on top of OAuth 2.0. Their roles must not be confused. [OpenID Connect specification](https://openid.net/specs/openid-connect-core-1_0.html).

Multi-factor authentication combines different identification factors. It should be considered according to risk, especially for privileged access. No single mechanism removes every risk.

## 4. Standards, guides and conventions

References must be used according to their scope:

- OWASP guides for authentication, authorization and REST security.
- OpenID Connect and OAuth when delegated identity is adopted.
- OWASP guides for password storage and session management.
- The project's policy on permissions, secrets, logs and retention.

The guides are technical recommendations; they are not a certification by themselves and do not guarantee legal compliance.

## 5. Best practices

These measures must be tailored to the risk and verified:

- Deny by default and grant the minimum permissions needed.
- Check access to every resource, even when its identifier is hard to guess.
- Store passwords with dedicated hash functions: transformations designed to make recovering the input difficult. They must include a salt, a random value per password; do not store plain text or use reversible encryption as the usual mechanism. [OWASP guide](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html).
- Protect sessions, expiration and logout; configure cookies according to the context. [Session management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html).
- Validate input and avoid inserting external values directly into queries or executable content.
- Protect operations against forged requests when credentials sent automatically by the browser are used.
- Keep secrets out of the code and test both allowed and denied access.

## 6. Integration with other technologies

A **trust boundary** separates components with different permissions or guarantees. Data from the browser, services and documents must be validated according to that boundary.

CORS controls certain cross-origin access in the browser; it does not authorize users. In document retrieval, permission filters must come from a verified identity and be applied before handing context to the model. [OWASP REST security](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html).

## 7. Decisions for the technical document

A **technical decision** must identify actors, sensitive data, threats, authentication, permissions, sessions, secrets and auditing.

Tests, owners and failure handling will be defined. Complex controls must not be prescribed without justifying their need, nor omitted because the system is a prototype. The priorities are recommendations of this corpus backed by the linked references.
