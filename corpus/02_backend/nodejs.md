# Node.js

| Field | Information |
|---|---|
| Category | JavaScript runtime environment |
| Scope | Services, tools, automation and integration |
| Reference | Official documentation; pin a compatible maintained version |
| Review date | November 4, 2026 |

## 1. Definition and characteristics

**Node.js is a runtime environment that lets you use JavaScript outside the browser**. Besides running the language, it provides access to capabilities such as files, networking and processes. It is neither a web framework nor a different language. [Official introduction](https://nodejs.org/learn/getting-started/introduction-to-nodejs).

The **event loop** coordinates the execution of tasks and their continuations. Many input and output operations can complete without blocking other requests while they wait. This does not make all code parallel or remove the cost of intensive computation. [Event loop and blocking](https://nodejs.org/learn/asynchronous-work/dont-block-the-event-loop).

A **package** bundles reusable code and its metadata. External packages extend capabilities, but their maintenance and compatibility must be reviewed.

## 2. Capabilities and role in a solution

Node.js can run server logic or local tools.

| Need | Possible role |
|---|---|
| HTTP services | Receive requests directly or through a framework. |
| Integration | Coordinate APIs, data and external services. |
| Tools | Process files, automate tasks and build interfaces. |
| AI systems | Connect clients and models or run compatible libraries. |

Using Node.js to build an interface does not mean it must also be the production server. Some tools generate files that other infrastructure serves later.

## 3. Selection criteria and limitations

This guidance from the corpus relates the environment to the expected workload:

- Consider it when the team uses JavaScript or TypeScript and its libraries cover the need.
- Assess its asynchronous model for coordinating operations that wait on the network.
- Measure computational tasks and evaluate processes, workers or specialized services when appropriate.
- Compare alternatives if the core of the work depends on a different scientific ecosystem.

Blocking the event loop with long-running work can affect other requests. Expensive operations must be limited, and uncontrolled processing of large inputs avoided. [Node.js recommendations](https://nodejs.org/learn/asynchronous-work/dont-block-the-event-loop).

## 4. Standards, conventions and tools

The references must distinguish language, runtime and tools:

- ECMAScript for JavaScript.
- Node.js APIs and release policy.
- ESM or CommonJS modules, depending on compatibility.
- TypeScript conventions if it is used.
- ESLint, formatting and testing selected by the project.
- Dependency declarations and the package manager's lockfile.

A **lockfile** records the exact resolved dependencies. It enables consistent installs, but it does not replace operating system compatibility or the review of updates.

## 5. Best practices

These recommendations aim to keep concurrency and dependencies under control:

- Handle errors in asynchronous operations and set timeouts.
- Avoid blocking APIs on critical paths of concurrent services.
- Limit the size and cost of processing external inputs.
- Separate transport, logic and data access.
- Keep configuration and secrets out of shared code.
- Define an orderly shutdown of connections and jobs when the process stops.
- Review dependencies and measure resources before increasing concurrency.

A fast response does not guarantee that the work has been persisted. Processes that must survive restarts need an explicit tracking and recovery mechanism.

## 6. Integration with other technologies

An **integration contract** defines data, operations and errors between components. Node.js can use databases and services built in other languages.

Browser APIs and server APIs are different. Packages, the module system and authentication mechanisms must be checked. TypeScript can help analyze contracts before running, but it does not remove the need to validate external data.

## 7. Decisions for the technical document

A **technical decision** must specify responsibilities, version, language, modules, dependencies, framework if applicable, and deployment.

Limits, errors, tests and handling of expensive jobs will also be defined. The capabilities are described in the official sources; the comparative criteria are recommendations of this corpus and do not guarantee performance for an unmeasured workload.
