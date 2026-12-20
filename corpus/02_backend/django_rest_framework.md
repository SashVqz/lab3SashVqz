# Django REST Framework

| Field | Information |
|---|---|
| Category | API framework built on Django |
| Scope | HTTP services and structured access to Django applications |
| Reference | DRF documentation; pin compatibility with Django and Python |
| Review date | November 4, 2026 |

## 1. Definition and characteristics

**Django REST Framework, or DRF, is a library for building web APIs on top of Django**. It is an additional dependency, not a capability identical to Django's core.

A **serializer** turns structures and objects into exchangeable representations and validates incoming data. Model serializers can reduce boilerplate, but they still require deciding fields and rules. [DRF serializers](https://www.django-rest-framework.org/api-guide/serializers/).

A **ViewSet** groups related actions; a router can generate their routes. These abstractions make common operations easier without guaranteeing that the resulting contract is the right one. [ViewSets](https://www.django-rest-framework.org/api-guide/viewsets/).

## 2. Capabilities and role in a solution

DRF can provide an access boundary for applications that use Django.

| Need | Possible role |
|---|---|
| Separate interface | Share data and operations with a web or mobile client. |
| Integration | Expose functionality to other services. |
| Information management | Create, query and update resources with validation. |
| Data or AI processes | Submit jobs and check results through defined operations. |

The API does not have to mirror every table. It must represent useful capabilities and control what information is exposed. Training or processing logic stays in the specialized components.

## 3. Selection criteria and limitations

The following criteria are recommendations of this corpus:

- Consider it when Django is adopted and an API contract is needed.
- Assess its abstractions to reduce repetition without hiding relevant rules.
- Compare alternatives if Django's capabilities are not needed.
- Avoid exposing complete models just because the tools make it easy.

Object-level permissions are not automatically applied to each item in a list. The query must be filtered to avoid returning unauthorized objects. Creation also requires specific checks. [Object permission limitations](https://www.django-rest-framework.org/api-guide/permissions/).

## 4. Standards, conventions and tools

The references must cover the language, the framework and the contract:

- HTTP and the adopted REST conventions.
- PEP 8 and PEP 257 for Python.
- Django and DRF conventions.
- Input, output and error schemas.
- OpenAPI through a compatible solution when contract documentation is required.
- Tests for operations and permissions.

Authentication identifies the requester; authorization determines which actions they are allowed to perform. Configuring the first does not automatically set all the rules of the second.

## 5. Best practices

These recommendations of this corpus aim to control the exposed data and operations:

- Declare input and output fields explicitly.
- Keep format validation separate from business rules.
- Set an explicit permission policy instead of relying on permissive defaults.
- Filter lists and check access to individual operations.
- Avoid repeated queries when serializing relationships and measure their cost.
- Set pagination and limits for large responses.
- Test authorized and denied access, and changes to protected fields.

The rules must be verified for every action, including custom ones. Using a ViewSet does not prove that authorization is sufficient. [Permissions guide](https://www.django-rest-framework.org/api-guide/permissions/).

## 6. Integration with other technologies

An **API contract** defines the operations, data and errors shared with its consumers. DRF can provide that contract to interfaces and services written in other languages.

The integration must specify identity, pagination, versioning and failure behavior. Database schema changes must not automatically carry over to the public contract. Long-running tasks require deciding how to start them, identify them and check their status.

## 7. Decisions for the technical document

A **technical decision** must justify DRF within Django and specify versions, resources, serializers, actions, permissions, filters and documentation.

Tests and compatibility with existing clients will be defined. The official sources support the capabilities; the criteria for choosing abstractions and organizing rules are recommendations of this corpus that can be adjusted to the project.
