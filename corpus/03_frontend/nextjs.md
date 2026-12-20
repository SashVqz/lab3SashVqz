# Next.js

| Field | Information |
|---|---|
| Category | React-based web framework |
| Scope | Websites, interfaces and applications with server capabilities |
| Reference | App Router documentation; pin Next.js, React and the environment |
| Review date | November 5, 2026 |

## 1. Definition and characteristics

**Next.js is a React-based framework that integrates route organization, rendering and server capabilities for web applications**. This entry refers to the App Router; its conventions must not be mixed with those of other routing systems without reviewing the differences.

A **server component** runs logic on the server according to the framework's flow. A **client component** enables interaction and the use of browser APIs. The `use client` directive marks client modules, but it does not mean their initial HTML is never generated on the server. [Server and client components](https://nextjs.org/docs/app/getting-started/server-and-client-components).

## 2. Capabilities and role in a solution

Next.js can coordinate presentation and operations close to the interface.

| Need | Possible role |
|---|---|
| Navigation | Organize pages, routes and shared layouts. |
| Content | Generate static or request-dependent representations. |
| Interaction | Combine visual components with React interactivity. |
| Integration | Query data and services from the server or the browser. |

It can connect to external APIs or include certain server operations. This does not require concentrating training, durable jobs or all of the product's logic inside the web framework.

## 3. Selection criteria and limitations

The following guidance consists of recommendations of this corpus:

- Consider it when React is used and integrated routing and rendering strategies are needed.
- Consider static generation for content that can be prepared in advance and server execution when there is a real need.
- Compare its complexity with a simpler React interface if those capabilities are not required.
- Check that the hosting supports the selected features.

The caching, revalidation and execution policy depends on the version and the APIs used. It must not be assumed that every query is cached or refreshed automatically. The deployment provider's limits also constrain duration, memory and connections.

## 4. Standards, conventions and tools

The references must specify the chosen model:

- React rules and App Router conventions.
- JavaScript or TypeScript and linting configuration.
- Route organization and Next.js special files.
- Boundaries between server and client modules.
- Conventions for data, errors, formatting and testing.

The framework provides mechanisms, but the authorization policy and the domain structure remain project decisions.

## 5. Best practices

These recommendations aim to preserve boundaries and control execution cost:

- Keep interactivity in the components that actually need it.
- Avoid sending secrets and internal data to the browser as props or content.
- Check identity and permissions in every protected server operation.
- Declare a caching and invalidation policy for each important piece of data.
- Separate presentation from rules and long-running processing.
- Test service errors, waiting states and navigation after the initial load.
- Measure asset size and interface responsiveness.

Running code on the server protects where it runs, but it does not prevent leaking a secret if it is included in the output sent to the client.

## 6. Integration and deployment

**Static export** generates distributable files without all the server execution capabilities. A server-based deployment offers other features and requires compatible operations. [Deployment options](https://nextjs.org/docs/app/getting-started/deploying).

Next.js can use databases, identity providers and services written in other languages. Connections, formats, errors and execution limits must be checked. For long-running jobs, a suitable mechanism for starting, tracking and recovering them should be defined, without assuming that a web request will stay open until they finish.

## 7. Decisions for the technical document

A **technical decision** must justify Next.js and specify version, routes, rendering mode, boundaries, data, caching and hosting.

Identity, permissions, external services and tests will also be defined. The official sources describe capabilities; the organization criteria are recommendations of this corpus that must respond to the requirements, without imposing a specific hosting provider.
