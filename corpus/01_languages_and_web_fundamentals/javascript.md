# JavaScript

| Field | Information |
|---|---|
| Category | Programming language |
| Scope | Interfaces, services, automation and integration |
| Reference | ECMAScript and environment APIs; check compatibility |
| Review date | November 4, 2026 |

## 1. Definition and characteristics

**JavaScript is a general-purpose programming language used in browsers and other runtime environments**. It organizes behavior through functions, objects, classes and modules.

**Dynamic typing** checks the types of values as operations run. The core language is specified by ECMAScript; the functions available for files, networking or the interface also depend on the environment. The DOM is the programmable representation of a web document, not a universal capability of every JavaScript runtime. [MDN introduction](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Introduction).

A **promise** represents the future result of an operation. The `async` and `await` syntax makes it easier to coordinate asynchronous operations; it does not automatically turn a computation into parallel work. [Promises guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises).

## 2. Capabilities and role in a solution

JavaScript can cover different responsibilities depending on its environment and libraries.

| Scope | Possible role |
|---|---|
| Browser | Interaction, forms, visualization and access to services. |
| Server | APIs and coordination of operations with an environment such as Node.js. |
| Tools | Automation and information processing. |
| AI solutions | Interfaces, model consumption and compatible execution through additional libraries. |

Sharing a language between client and server does not mean sharing code or permissions. Code sent to the browser must be considered accessible to the user.

## 3. Selection criteria and limitations

The following criteria are recommendations of this corpus:

- Consider it for web interaction and for teams experienced in its ecosystem.
- Assess whether the environment APIs and libraries cover the required operations.
- Compare it with TypeScript when data contracts and maintenance justify static checking.
- Measure intensive tasks before selecting the environment for scientific computing or models.

Implicit type conversions can produce unexpected results. External requests can fail, complete out of order or remain pending. The design must account for these behaviors and not assume that an asynchronous execution always finishes successfully.

## 4. Standards, conventions and tools

A **style guide** sets agreements on formatting and organization. There is no single mandatory guide for all JavaScript applications. References:

- Language: [ECMAScript specification](https://tc39.es/ecma262/), checked against the supported environments.
- APIs: documentation of the chosen browser or server.
- Analysis: ESLint with agreed rules.
- Formatting: Prettier or another compatible tool.
- Names, modules, documentation and tests: project conventions.

A feature present in the draft standard must not be assumed to be available in every environment. Analysis and formatting tools do not replace functional tests.

## 5. Best practices

These recommendations reduce coordination and data handling errors:

- Validate external information before using it.
- Avoid ambiguous conversions and document units and formats.
- Handle promise rejections and set limits on network operations.
- Separate interaction, service access and business rules.
- Do not insert untrusted content as executable HTML.
- Control dependencies and test the browsers or versions that are actually supported.
- Avoid global variables and shared mutations without a clear owner.

Cancellation and retries depend on the API being used; they must not be assumed just because promises are used.

## 6. Integration with other technologies

An **exchange contract** defines operations, data and errors between components. JavaScript can consume APIs written in other languages and use JSON, a text-based data interchange format.

Dates, missing values and numeric representations must be agreed upon. JSON values received still need validation. A package that uses Node.js APIs is not automatically usable in the browser, even if it is written in JavaScript.

## 7. Decisions for the technical document

A **technical decision** must state responsibilities, supported environments, module system, conventions, validation and tests.

Libraries, dependency maintenance and behavior on external failures will also be specified. The linked sources describe the language; the selection and organization preferences are recommendations of this corpus and do not presuppose a full web application.
