# React

| Field | Information |
|---|---|
| Category | User interface library |
| Scope | Interactive interfaces and information visualization |
| Reference | Official documentation; pin versions of React and its integrations |
| Review date | November 4, 2026 |

## 1. Definition and characteristics

**React is a JavaScript library for building user interfaces with components**. A component is a unit of interface with its own logic and presentation.

**Props** are data a component receives; **state** is information it keeps to represent changes. React lets you describe the interface that corresponds to that data and update it when the data changes. JSX is a syntax commonly used to express the visual structure within the code. [Official introduction](https://react.dev/learn).

React does not by itself make every decision for an application: navigation, data access, authentication and deployment require design and, depending on the case, additional tools.

## 2. Capabilities and role in a solution

React can act as the interaction layer without determining the technologies of the rest of the system.

| Need | Possible contribution |
|---|---|
| Forms and editing | Reusable components and state updates. |
| Dashboards and visualization | Presentation of data from services. |
| Conversation | Message interface, waiting states and results. |
| Process management | Job tracking and result lookup. |

A React interface can connect to services written in Python, JavaScript or other languages. It does not train models or replace server logic just because it displays their results.

## 3. Selection criteria and limitations

The following criteria are recommendations of this corpus, not React requirements.

- Consider it when the interface has frequent interaction and reusable components.
- Compare the benefit with HTML and templates for simple pages with little interaction.
- Assess the team's experience and the cost of maintaining dependencies.
- Define the rendering strategy, that is, where and when the initial representation of the interface is generated.

Rendering on the client, on the server or at build time requires different infrastructure decisions. React by itself does not guarantee accessibility, search engine ranking or good performance. For processes without a graphical interface, it may add no value.

## 4. Standards, conventions and tools

The **Rules of React** set usage conditions that affect correctness; formatting conventions are separate agreements. References:

- [Rules of React](https://react.dev/reference/rules).
- Rules of Hooks and the official ESLint plugin.
- The adopted JavaScript or TypeScript conventions.
- Consistent formatting, for example with Prettier.
- The accessibility requirements selected for the interface.

A **Hook** is a function that lets you use React capabilities from components or from other Hooks. The specific rules of each API and version must be followed.

## 5. Best practices

The following practices combine official rules with organization recommendations.

- Keep rendering free of side effects and do not mutate props or state directly, in line with the Rules of React.
- Avoid storing several copies of the same data without defining which one is the source of truth.
- Separate presentation, service access and transformations when it makes each part easier to test.
- Show loading, error and empty states.
- Check keyboard navigation, labels and form behavior.
- Measure before adding optimizations that complicate the code.

Render purity and state handling are documented in the [official rules](https://react.dev/reference/rules).

## 6. Integration with other technologies

A **communication contract** defines the data and operations shared with the server. It must establish how that data is fetched, updated and presented.

The server must validate inputs and permissions even if the interface already checks them. Private credentials must not be included in the code sent to the browser. The integration must account for network errors, cancellations and concurrent updates.

## 7. Decisions for the technical document

A **technical decision** about React must justify the need for interaction and specify language, rendering strategy, navigation, state, communication, accessibility and tests.

Additional libraries, versions and server responsibilities will also be identified. These decisions must not be inferred automatically from the name React. The linked rules are official references; the selection criteria are a synthesis of this corpus.
