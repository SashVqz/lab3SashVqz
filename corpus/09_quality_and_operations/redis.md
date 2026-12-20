# Redis

| Field | Information |
|---|---|
| Category | Quality, operations and auxiliary storage |
| Scope | Caching, temporary state, coordination and messaging |
| Reference | Redis; capabilities depend on version, configuration and client |
| Review date | November 5, 2026 |

## 1. Definition and characteristics

Redis is a data structure storage and processing system that works mainly in memory and supports configurable persistence. Its structures include strings, hashes, lists, sets and streams, among others. See the [official catalog of data types](https://redis.io/docs/latest/develop/data-types/).

A cache is a copy of information that speeds up access by avoiding a repeated query or calculation. Redis can play that role, but its uses are not limited to it. It must be defined whether it holds rebuildable information or takes part in storing state that cannot be lost.

## 2. Capabilities and role in a solution

Redis can reduce repeated reads, hold sessions, manage counters or support exchanges between components. Adding it requires a concrete purpose.

| Need | Possible role |
|---|---|
| Repeated queries or calculations | Result cache |
| State shared between instances | Sessions or temporary information |
| Distributing notifications | Publish and subscribe |
| History of processable messages | Streams with consumption policies |

It can support applications, data processes and AI services. When storing model outputs, reusable answers must be distinguished from results tied to identity, permissions or context.

## 3. Selection criteria and limitations

It is worth considering when a measurement shows benefits from fast access or when there is a need for shared state. Adding it brings another service, memory consumption, monitoring and recovery decisions. A simple application can work well without an external cache.

Cached data can become stale. Expiration limits its lifetime, but it does not guarantee that each change at the source is reflected immediately. Eviction policies based on available memory can also remove information; they must be compatible with the intended use.

Redis must not become the primary storage by accident. Durability depends on its configuration and on the failures it is meant to withstand.

## 4. Standards, conventions and tools

The project must establish operational and access conventions:

- Key names and separation between uses.
- Format and version of serialized values.
- Expiration times and invalidation.
- Memory limits and eviction policies.
- Privileges, connection protection and credentials.
- Compatible client libraries and connection management.

In the cache-aside pattern, the application checks the cache and fetches from the source whatever it does not find. Its [official documentation](https://redis.io/docs/latest/develop/use-cases/cache-aside/) serves as a reference for designing reads and invalidation; it does not remove concurrency issues.

## 5. Best practices

The application must decide how it behaves if Redis is unavailable. When the cache is optional, access to the source needs limits to avoid a sudden overload. Keys must include the context that determines whether the result is valid and avoid mixing data between users.

Persistence can use RDB snapshots or AOF logs, with different costs and loss windows. Recovery of the chosen configuration must be tested, according to the [persistence documentation](https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/).

## 6. Integration and messaging

Redis is used from Python, Node.js and many frameworks. Mixing an evictable cache with state whose loss is unacceptable must be avoided unless it is planned.

Pub/Sub distributes messages to connected subscribers and offers at-most-once delivery, with no recovery of lost messages. Streams support other patterns with retention and consumption tracking, which require explicit configuration and management. See [Redis Pub/Sub](https://redis.io/docs/latest/develop/use-cases/pub-sub/).

## 7. Decisions for the technical document

The proposal must justify its purpose, data, sizes, expiration and tolerance to loss or staleness. It must set memory, persistence, recovery and security policies. For messaging it will specify guarantees and duplicate handling; for caching, invalidation, measurement of the benefit and behavior on failure.
