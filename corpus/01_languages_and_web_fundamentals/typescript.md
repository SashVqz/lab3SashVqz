# TypeScript

| Field | Information |
|---|---|
| Category | Programming language |
| Scope | Interfaces, services, tools and libraries |
| Reference | Official documentation; pin the compiler and runtime environment |
| Review date | November 4, 2026 |

## 1. Definition and characteristics

**TypeScript is a language built on JavaScript that adds a type system to analyze code before it runs**. It is usually compiled to JavaScript to run in a browser or compatible environment.

**Static typing** checks that operations and types are compatible before the program runs. A type interface describes the expected shape of an object. These declarations do not make external data valid and do not replace runtime checks. [Official handbook](https://www.typescriptlang.org/docs/handbook/intro.html).

TypeScript helps express contracts, detect incompatibilities and change code with tool support. By itself, it does not provide a graphical interface, server, storage or security controls.

## 2. Capabilities and role in a solution

TypeScript can share a language and definitions across components, as long as each one respects its runtime boundaries.

| Scope | Possible role |
|---|---|
| Interface | Components, forms, navigation and interaction. |
| Server | APIs and service coordination on an environment such as Node.js. |
| Tools | Automation, service clients and extensions. |
| AI applications | Interface, model integration and response processing through compatible libraries. |

Sharing types between client and server makes coordination easier, but it does not guarantee that a network response matches the declared contract.

## 3. Selection criteria and limitations

The following criteria are proposals from this corpus for assessing the cost of adoption.

- Prioritize it when there are relevant data contracts, frequent changes or collaboration between developers.
- Consider adopting it if the required libraries offer maintained type definitions.
- Weigh its benefit against the configuration effort for very small scripts.
- Do not choose it to speed up computation just because types are added: performance depends on the code and the environment.

**Strict mode** groups additional compiler checks. Enabling it helps detect problems, but its rules can evolve; updating the compiler may require changes. [strict option](https://www.typescriptlang.org/tsconfig/strict.html).

## 4. Standards, conventions and tools

**Style conventions** are team agreements; there is no single mandatory guide for all TypeScript applications. References and tools:

- Type system: the official TypeScript handbook.
- Configuration: `tsconfig.json` and `strict` mode.
- Linting: [ESLint with typescript-eslint](https://typescript-eslint.io/getting-started/).
- Formatting: [Prettier](https://prettier.io/docs/).
- Names, documentation and structure: the convention declared by the project.

The guidelines for contributing to the TypeScript compiler must not be presented as universal rules for its users.

## 5. Best practices

The following **best practices** are recommendations of this corpus for keeping typing useful:

- Validate external data before treating it as reliable information.
- Reserve `any`, which disables checks, for justified exceptions; analyze unknown values first.
- Avoid type assertions used only to silence compiler errors.
- Separate the public representation of data from internal details.
- Type-check and run tests; they are complementary checks.
- Pin compatible versions of the compiler, libraries and tools.

## 6. Integration with other technologies

An **API contract** defines the operations and data exchanged between components. TypeScript can represent those contracts and consume services written in other languages, including Python.

The technical document must specify modules, platform and exchange format. Shared types must not carry credentials or expose internal data to the browser. The chosen libraries must work in the intended environment; a server library is not automatically compatible with the browser.

## 7. Decisions for the technical document

A **technical decision** must specify which components will use TypeScript, which environment will run them and what level of checking will be required.

The compiler, strict configuration, conventions, external validation, testing strategy and contract maintenance will be defined. If the benefit over JavaScript is not justified, it will be recorded as a pending alternative. The linked references describe capabilities; the selection priorities are recommendations of this corpus.
