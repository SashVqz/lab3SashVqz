# Client-server, monolith and microservice architectures

| Field | Information |
|---|---|
| Category | Software architecture |
| Scope | Applications, services and distributed systems |
| Reference | Organization, communication and deployment units |
| Review date | November 5, 2026 |

## 1. Definition and characteristics

Client-server architecture is an organization in which some components request capabilities and others provide them. A client can be a browser, a program or an automated process.

A monolith is an application deployed as one main unit. A modular monolith keeps internal boundaries between features even though they are released together. Microservices are services with bounded responsibilities that can evolve and be deployed independently.

These categories describe different aspects. A client-server system can have a monolithic backend or several services; a monolith can have replicas and auxiliary processes.

## 2. Capabilities and role in a solution

The chosen organization shapes communication, data ownership, deployment and operation. It can apply to interactive applications, processing platforms or model services.

| Organization | Benefit it can bring |
|---|---|
| Client-server | Share capabilities and centralize controls |
| Monolith | Simplify deployment and internal coordination |
| Modular monolith | Separate responsibilities without distributing them |
| Microservices | Decouple changes and resources for bounded capabilities |

These benefits depend on the design and the team. [Microsoft's microservices guide](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/microservices) explains both the autonomy and the costs of distributed coordination.

## 3. Selection criteria and limitations

A modular monolith is usually a reasonable option when a small team needs to iterate on a domain that is still changing. This is a recommendation of this corpus, not a universal rule. It should be revisited if there are clear boundaries and needs for independent deployment or scaling.

Microservices can fit autonomous teams and distinct capabilities, but they add partial failures, remote communication, observability and consistency across services. Splitting by tables or creating many interdependent services does not guarantee autonomy.

The number of users does not determine the architecture by itself. Load, costs and contention points must be measured before distributing features.

## 4. Standards, conventions and tools

These architectures do not impose a language or a single style guide. The relevant practices are:

- Explicit functional boundaries and responsibilities.
- Versioned communication contracts.
- Data ownership and controlled access.
- Automated deployment and testing.
- A record of architecture decisions.
- Observability and failure handling suited to the system.

[Microsoft's design principles](https://learn.microsoft.com/en-us/azure/architecture/guide/design-principles/) offer criteria for distributed systems. They must be adapted to the context, without turning every recommendation into mandatory infrastructure.

## 5. Best practices

The design should separate responsibilities before separating processes. In a monolith, indiscriminate dependencies between modules should be prevented. In microservices, access to another service's data must respect contracts and ownership, avoiding hidden coupling through shared tables.

Remote communication needs timeouts and error handling. Retries must account for duplicates and must not make an outage worse. An operation that spans services may require compensations or intermediate states; a global transaction should not be promised without justifying its mechanism.

## 6. Integration with other technologies

Python and Node.js can implement monolithic servers or independent services. Docker makes packaging easier, but it does not turn an application into microservices. A queue can move long-running jobs out of the request cycle without forcing the whole system to be redistributed.

Databases, APIs and monitoring tools are selected after responsibilities and guarantees have been defined.

## 7. Decisions for the technical document

The proposal must describe components, deployment units, communications and data ownership. It will justify the option by team size, pace of change, load and availability. It must explain how failures, transactions and evolution are handled, as well as which signals would prompt revisiting the architecture in the future.
