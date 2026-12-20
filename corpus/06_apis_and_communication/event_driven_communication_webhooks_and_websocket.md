# Event-driven communication, webhooks and WebSocket

| Field | Information |
|---|---|
| Category | APIs and communication |
| Scope | Integrations, notifications, asynchronous jobs and interaction |
| Reference | Application events, HTTP deliveries and the WebSocket protocol |
| Review date | November 5, 2026 |

## 1. Definition and characteristics

An event is a representation of something that happened in a system, such as a process finishing. Event-driven communication lets other components react to that fact. A command, by contrast, requests that an action be performed and can be rejected.

A webhook is a notification that a sender delivers through an HTTP request to an agreed address. WebSocket is a protocol that enables two-way communication over a persistent connection. They are different mechanisms: an event can be carried by either of them or through messaging. The protocol is defined in [RFC 6455](https://www.rfc-editor.org/rfc/rfc6455.html).

## 2. Capabilities and role in a solution

These mechanisms decouple interactions and communicate changes without requiring constant polling of the original service. The choice depends on the flow and the guarantees needed.

| Need | Alternative to consider |
|---|---|
| Receiving changes from an external service | Webhook |
| Interactive exchange in both directions | WebSocket |
| Deferred processing with message recovery | Queue or persistent event log |
| Occasionally checking the status of a job | Periodic HTTP polling |

A conversation, a dashboard update or the end of a training run can use different mechanisms. The need to notify does not by itself require a microservices architecture.

## 3. Selection criteria and limitations

Webhooks require a reachable receiver and an agreement on authenticity, retries and responses. WebSocket keeps connections open and requires handling disconnections, resources and load balancing. When an occasional update is enough, periodic polling can simplify operation.

Delivery, ordering and retention of messages depend on the specific solution. WebSocket does not by itself provide a persistent history or recovery after reconnecting. An active connection does not prove that a business action finished successfully either.

## 4. Standards, conventions and tools

The communication contract must select and document:

- HTTP for webhooks and RFC 6455 for WebSocket.
- Schema, identifier, type and version of each message.
- Identification of the sender, recipient and related operation.
- Rules for acknowledgment, retries, ordering and expiration.
- Authentication and integrity validation appropriate to the provider.

[GitHub's webhook best practices](https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks) offer a reference implementation. Its headers, timeouts and specific rules are not a universal standard.

## 5. Best practices

Idempotency is the property that lets an operation be repeated without multiplying its intended effect. When duplicates can arrive, the receiver must recognize them and avoid repeated effects. It must also anticipate messages that are delayed, out of order or incompatible with the current state.

The receiver must validate the origin and the content before processing. Providers that sign deliveries require verifying the signature according to their contract; see [validating GitHub webhook deliveries](https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries). If receipt is acknowledged before the work finishes, there must be a consistent persistence and recovery strategy.

## 6. Integration with other technologies

Python or Node.js services can receive webhooks and maintain WebSocket channels. Long-running tasks usually benefit from independent workers. The interface must distinguish receipt, execution and completion, and rebuild the state after a disconnection from a reliable source.

## 7. Decisions for the technical document

The proposal must identify producers, consumers, messages and transport. It must specify acceptable latency, persistence, duplicates, ordering, retries, access control and recovery. The choice will be justified by the needs of the exchange and the operational capacity, avoiding promises of exactly-once delivery or processing without a design that supports them.
