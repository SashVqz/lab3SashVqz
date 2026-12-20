# MySQL

| Field | Information |
|---|---|
| Category | Persistence and modeling |
| Scope | Transactional applications, services, information management |
| Reference | MySQL; 8.4 manual for the capabilities cited |
| Review date | November 5, 2026 |

## 1. Definition and characteristics

MySQL is a relational database management system that organizes information in tables and lets you query it with SQL. It runs as a service that applications and tools connect to. Its architecture supports storage engines, components that determine how data is stored and managed.

InnoDB is a transactional MySQL engine that provides foreign keys, row-level locking and crash recovery. The guarantees of an operation depend on the engine, the isolation level and the durability configuration; they must not be extrapolated to every table. See the [official introduction to InnoDB](https://dev.mysql.com/doc/refman/8.4/en/innodb-introduction.html).

## 2. Capabilities and role in a solution

MySQL can act as the primary source of structured, shared data. It applies to user records, inventories, experiments, process runs, permissions and model metadata. Transactions group changes that must be committed or rolled back together.

Its usual role is to store information and enforce integrity constraints. Large files and training artifacts can be stored outside the database, keeping their identifiers and metadata in it. This separation requires coordinating deletions and updates.

## 3. Selection criteria and limitations

It is worth considering when there are clear relationships, structured queries and operational experience with its ecosystem. The choice over PostgreSQL, MariaDB or SQLite must respond to concrete requirements, service availability and tool compatibility.

It does not remove the need to design indexes or analyze queries. A poor schema or a long-running transaction can cause locking and latency. Replication introduces decisions about availability and read lag; adding replicas does not remove every write limit. For large analytical workloads a specialized system may be more suitable.

## 4. Standards, conventions and tools

The project must specify the conventions it will use; there is no single mandatory style guide for all MySQL schemas. The main references are:

- SQL and the specifics of the MySQL dialect.
- A consistent naming convention for tables, columns and constraints.
- Versioned migrations and review of schema changes.
- Parameterized queries and accounts with least privilege.
- Explicit character set, collation and SQL modes.

SQL modes affect validation and statement behavior. They must be kept consistent across environments and checked during upgrades, according to the [SQL modes manual](https://dev.mysql.com/doc/refman/8.4/en/sql-mode.html).

## 5. Best practices

The design must express rules through appropriate types, keys, uniqueness and constraints supported by the chosen version. Unnecessarily long transactions should be avoided, and the execution plans of relevant queries should be checked with representative data.

Backups must meet recovery objectives and be tested through restores. A replica can reproduce accidental deletions and does not replace an independent backup. The choice between logical backups, physical backups and log-based recovery depends on the environment; see [backup and recovery](https://dev.mysql.com/doc/refman/8.4/en/backup-and-recovery.html).

## 6. Integration with other technologies

MySQL integrates with Python and Node.js through drivers and data access libraries. An ORM translates object operations into queries, but it does not remove engine differences or guarantee efficient queries. The driver, the migrations and the connection pool used by each service must be verified.

## 7. Decisions for the technical document

The proposal must justify why MySQL satisfies the expected relationships, transactions and queries. It must identify the version, engine, schema, main indexes, isolation, connection management, security and recovery. Replication or scaling needs will be justified by the expected load and availability, without assuming them as universal requirements.
