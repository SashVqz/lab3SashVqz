# Deployment, monitoring and backups

| Field | Information |
|---|---|
| Category | Quality and operations |
| Scope | Applications, services, data systems and AI workloads |
| Reference | Releasing, observing and recovering systems |
| Review date | November 5, 2026 |

## 1. Definition and characteristics

Deployment is the process of putting a version of the software and its configuration into a runtime environment. Monitoring is the collection and evaluation of signals that reveal its state. A backup is a recoverable copy of information intended to restore it after loss or corruption.

These activities connect development decisions with service continuity. Their complexity must match the impact of an outage and the information that must be preserved.

## 2. Capabilities and role in a solution

Deployment publishes changes; monitoring helps detect problems; recovery restores a usable state. They are relevant both for interactive applications and for scheduled processes or model services.

Metrics are aggregatable numerical measurements; logs describe events; traces link operations across components. Latency, traffic, errors and saturation are useful signals for services, according to the [Google SRE monitoring guide](https://sre.google/sre-book/monitoring-distributed-systems/). In batch processes, completion, delay and result quality also matter.

## 3. Selection criteria and limitations

The solution can range from a simple deployment on one server to a managed platform. Availability, load, team experience, costs and the need for specialized resources must be considered.

Redundancy improves continuity against certain failures, but it does not replace backups. A replica can reproduce an erroneous deletion. Likewise, getting a response from a process does not prove that the user can complete an important operation.

A monitoring tool does not guarantee useful alerts: you have to define which condition requires action and who will respond to it.

## 4. Standards, conventions and tools

The project must agree on operational practices proportionate to its risk:

- Artifacts and configuration identifiable by version.
- Automated deployments and post-deployment checks.
- Structured logs and operation correlation.
- Service objectives and actionable alerts.
- Backup, retention and restore policies.
- Incident procedures and responsibilities.

RPO is the maximum acceptable data loss expressed as a time interval. RTO is the target time to recover the service. Both must be defined from real needs, without assigning arbitrary values.

## 5. Best practices

Each deployment must make it possible to identify what changed and to check representative operations. Rolling back to a previous version must take migrations and data into account: reverting code does not necessarily undo an incompatible schema change.

Backups must include the elements needed to rebuild the system, with controlled access and separation from the failure they are meant to cover. Frequency, retention and location depend on the recovery objectives. Restoring periodically proves their usefulness better than only checking that the file was created.

Database systems offer different mechanisms. PostgreSQL documents logical backups, physical backups and continuous archiving, each with its own requirements, in its [backup and restore guide](https://www.postgresql.org/docs/current/backup.html). Files of a running database must not be copied without following a compatible procedure.

## 6. Integration with other technologies

Docker can package applications, while databases and storage need persistent management independent of the container lifecycle. Long-running tasks need to preserve state and results if they must be recovered after an interruption.

In AI systems, the models, configurations and data needed to bring the service back must be identified. Operational logs must avoid unnecessary exposure of sensitive information.

## 7. Decisions for the technical document

The proposal must state hosting, release process, owners, checks and recovery from failed deployments. It will also define signals, alerts, backups, retention, RPO and RTO. It must justify how a full restore will be verified and which external dependencies limit recovery.
