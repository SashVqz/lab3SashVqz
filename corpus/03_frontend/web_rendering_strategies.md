# Web Rendering Strategies

| Field | Information |
|---|---|
| Category | Web presentation and architecture |
| Scope | Websites, interfaces and web applications |
| Reference | General concepts; implementation depends on the framework |
| Review date | November 5, 2026 |

## 1. Definition and characteristics

**Web rendering is the process of producing the representation that the browser shows to the user**. The strategy determines where and when the content is generated and how it becomes interactive.

**Client-side rendering, CSR**, builds content through code that runs in the browser. **Server-side rendering, SSR**, generates HTML on the server when handling requests. **Static site generation, SSG**, prepares pages before they are requested, usually at build time. [Rendering concepts, web.dev](https://web.dev/articles/rendering-on-the-web).

**Hydration** attaches interactive logic to previously generated HTML. Displaying a page and having all its controls working are not necessarily the same moment.

## 2. Capabilities and role in a solution

The strategies respond to different content and interaction needs.

| Strategy | Situation that may favor it |
|---|---|
| CSR | Frequent interaction with information obtained from services. |
| SSR | Content generated per request or per user. |
| SSG | Information that can be prepared and distributed as files. |
| Hybrid | Routes or components with different requirements. |

This table is guidance from this corpus, not an automatic selection rule. Angular and other frameworks allow combining modes; the capabilities and constraints of the version in use must be verified. [Angular hybrid rendering](https://angular.dev/guide/ssr).

## 3. Selection criteria and limitations

The decision must evaluate the complete user journey, not just the first visible content:

- Update frequency and need for personalization.
- Required interaction and amount of JavaScript shipped.
- Users' devices, networks and browsers.
- Available infrastructure and running cost.
- Initial access to the content by people and by crawlers.

SSR can add work to the server and still require JavaScript on the client. SSG needs a mechanism to refresh content. CSR can delay information if it depends on several downloads. No mode by itself guarantees performance, accessibility or search engine ranking.

## 4. Conventions and tools

The agreements must make the strategy for each part explicit:

- Classification of routes and components by mode.
- Policy for data fetching, temporary storage and invalidation.
- Boundaries between server and browser code.
- Selected load and interaction metrics.
- Tests for initial navigation, subsequent navigation and errors.

A **cache** keeps results for reuse. **Invalidation** determines when they stop being valid. Both decisions must account for updates and privacy; enabling a framework option is not enough.

## 5. Best practices

These recommendations of this corpus make it possible to compare alternatives with evidence:

- Measure representative routes with devices and networks suited to the intended audience.
- Avoid shipping logic or data that only the server needs.
- Show understandable waiting states and useful content when possible.
- Check consistency between the initial HTML and later interaction.
- Define which data can be shared in a cache and which depends on identity.
- Review keyboard navigation, focus and messages after dynamic changes.
- Avoid converting the whole application to a single mode without analyzing its parts.

A fast initial load can coexist with slow interactions. The analysis must consider both aspects and resource consumption.

## 6. Integration with components and deployment

A **server component** runs its logic in the server environment according to the framework's model. That classification must not be confused with all HTML being generated dynamically on every request.

In Next.js, client components can take part in generating the initial HTML and then become interactive in the browser. The module boundary and the generation strategy are related but different decisions. [Server and client components](https://nextjs.org/docs/app/getting-started/server-and-client-components).

The deployment must support the capabilities actually used. A static export does not automatically provide the features that require server execution.

## 7. Decisions for the technical document

A **technical decision** must state the mode per route, data access, caching, personalization, JavaScript budget and hosting.

Metrics and tests will be defined to compare results. The sources provide concepts and specific mechanisms; the selection criteria are recommendations of this corpus that must be verified against the intended interface and workload.
