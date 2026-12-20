# Layered architecture and the MVC pattern

| Field | Information |
|---|---|
| Category | Architecture and software organization |
| Scope | Applications, services and processes with several responsibilities |
| Reference | Separation principles; terminology adaptable to the framework |
| Review date | November 4, 2026 |

## 1. Definition and characteristics

**Layered architecture is a way of organizing software that groups responsibilities and defines which dependencies are allowed between them**. A layer is a logical separation; a tier is a physical deployment separation. Several layers can run within a single process. [Microsoft's N-tier architecture](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/n-tier).

**The MVC pattern, model-view-controller, separates domain information and behavior, presentation, and the handling of interactions**. The model is not just the database: it also represents relevant state and operations. Specific implementations vary. [Overview of MVC](https://learn.microsoft.com/en-us/aspnet/core/mvc/overview).

Layers and MVC are neither synonyms nor mutually exclusive alternatives. They can be combined as long as their responsibilities are clear.

## 2. Capabilities and role in a solution

Separation helps change and verify one responsibility without depending on every detail of the system.

| Responsibility | Possible role |
|---|---|
| Input or presentation | Receive requests, commands or interactions. |
| Application | Coordinate operations and their results. |
| Domain | Express the rules and concepts of the problem. |
| Infrastructure | Access files, databases or services. |

This table is a suggested organization, not a mandatory structure. A training process can separate coordination, data transformation and resource access without needing views. MVC is relevant when there are interactions and presentation worth distinguishing.

## 3. Selection criteria and limitations

The following criteria are recommendations of this corpus:

- Adopt separations when they reduce dependencies and make testing or foreseeable changes easier.
- Keep a simpler organization in small scripts with a clear responsibility.
- Avoid creating layers that only forward calls without providing a useful boundary.
- Do not turn each layer into a service by default; deployment separation introduces additional communication and failures.

A **modular monolith** is an application deployed as a single unit and organized into modules with defined responsibilities. It can use layers or MVC. Modularity does not require microservices, nor does it guarantee independence between components by itself.

## 4. Conventions and references

A **contract between components** defines the operations and data one part offers to another. To document the architecture it is advisable to declare:

- Responsibilities of each module or layer.
- Allowed and forbidden dependencies.
- Input, output and error contracts.
- Where rules and transaction boundaries live.
- Terminology and conventions of the framework used.

There is no universal rule that imposes three layers, specific folder names or an identical location for every rule. Microsoft's references illustrate principles; they do not require using its platform.

## 5. Best practices

These recommendations turn conceptual separation into verifiable behavior:

- Keep important rules out of interface handlers and transport dependencies.
- Avoid dependency cycles that make modules inseparable.
- Centralize each rule without creating a general component that concentrates everything.
- Keep operations that modify data or produce external effects explicit.
- Test rules with controlled data and verify integrations separately.
- Check whether each abstraction makes a specific change or check easier.

An **external effect** is an observable change outside a function, such as writing data or sending a request. Identifying it helps control errors and testing.

## 6. Integration with other technologies

The architecture establishes where frameworks, storage and models sit. A framework should take on specific responsibilities without automatically defining every boundary.

Communication can happen through local calls or network contracts. The direction of calls and the direction of code dependencies must be documented; they do not always match when interfaces are used. Splitting folders without controlling imports does not ensure a layered architecture.

## 7. Decisions for the technical document

A **technical decision** must describe components, responsibilities, dependencies and deployment. It must also explain what MVC means in the chosen framework and which layers are needed.

Verifiable rules will be defined, for example which modules can access storage, along with tests to check the boundaries. The organizational proposals are a synthesis of this corpus and must be justified by the system's complexity, not by terminology preferences.
