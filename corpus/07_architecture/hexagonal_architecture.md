# Hexagonal architecture

| Field | Information |
|---|---|
| Category | Software architecture |
| Scope | Applications with rules and multiple interfaces or integrations |
| Reference | Ports and adapters architecture |
| Review date | November 5, 2026 |

## 1. Definition and characteristics

Hexagonal architecture is a way of organizing software that separates the application's capabilities from the external mechanisms used to access them. It is also called the ports and adapters architecture.

A port is an interaction contract defined in the application's own terms. An adapter is an implementation that connects that contract to a specific technology or interface. The original proposal lets the application be driven from different interfaces and tested in isolation; the hexagon does not require six components. See [Alistair Cockburn: Hexagonal Architecture](https://alistair.cockburn.us/hexagonal-architecture).

## 2. Capabilities and role in a solution

This architecture keeps rules stable when interfaces, storage or providers change. The same capability can be used from an API, a command line or a scheduled process.

| Element | Possible responsibility |
|---|---|
| Application core | Coordinate a use case and apply its rules |
| Input port | Expose a meaningful operation |
| Input adapter | Translate an external request into that operation |
| Output port | Describe a required collaboration |
| Output adapter | Access storage, messaging or services |

It can be applied to information management, scientific processing or systems with AI models. It does not require deploying each part separately.

## 3. Selection criteria and limitations

It is worth considering when there are important rules, several entry points or replaceable integrations, and a clear need for independent testing. It helps contain dependencies, but it does not make every provider interchangeable without effort.

Its cost includes contracts, transformations and coordination between components. For short scripts or applications with little logic it can introduce more work than it saves. The separation must respond to real responsibilities and variations, not create interfaces for every function.

## 4. Standards, conventions and tools

Hexagonal architecture is a design guideline, not a standard that imposes folder names. The usual conventions are:

- Dependency inversion.
- Separation between application logic and infrastructure.
- Ports expressed as behavioral contracts.
- Injection of collaborators.
- Tests for use cases and for adapters.

The [AWS hexagonal architecture guide](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/hexagonal-architecture.html) describes the separation and its implications. Code conventions must be adapted to the language and framework used.

## 5. Best practices

The core must express operations and rules without depending directly on HTTP, a provider's schemas or database details. Adapters translate external formats and technical errors into contracts the application understands.

Ports should be small and respond to real needs. An overly generic abstraction can hide necessary capabilities and complicate the design. Transaction boundaries, authorization and errors must have explicit owners; splitting code into folders does not settle those decisions.

Tests with test doubles let you check rules in isolation, but they must be complemented by integration tests that verify the real behavior of the adapters.

## 6. Integration with other technologies

Web frameworks can act as input; an ORM, a model provider or a messaging library can be part of output adapters. There is no need to reproduce the whole framework inside a layer of your own.

This design can live inside a monolith or an independent service. How the system is distributed and the direction of dependencies are separate decisions.

## 7. Decisions for the technical document

The proposal must identify the rules to isolate, use cases, ports, adapters and transaction boundaries. It must justify which expected changes outweigh the cost of the separation and how the contracts will be verified. It will also state which external dependencies stay outside the core and which simplifications are adopted deliberately.
