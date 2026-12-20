# SQLite

| Field | Information |
|---|---|
| Category | Embedded SQL database engine |
| Scope | Local applications, tools and persistence with simple operation |
| Reference | Official documentation; check the library and connection options |
| Review date | November 4, 2026 |

## 1. Definition and characteristics

**SQLite is a SQL database engine that is embedded in an application's process and can store information in a local file**. It does not need a separate database server for typical use.

It supports tables, queries, indexes and transactions. Its architecture addresses different needs from those of a client-server database system. It should not be seen only as a test database, nor assumed to be suitable for any workload. [Appropriate uses for SQLite](https://www.sqlite.org/whentouse.html).

The **SQL dialect** is the set of constructs the engine supports. SQLite implements much of SQL and has specifics that must be verified when migrating from another system. [SQLite language](https://www.sqlite.org/lang.html).

## 2. Capabilities and role in a solution

SQLite can provide persistence without adding a separate service.

| Need | Possible role |
|---|---|
| Local application | Data and configuration queryable through SQL. |
| Analysis tool | Preparing and querying structured information. |
| Prototype | Validating operations in a small environment. |
| Data or AI process | Metadata, runs and results of controlled scope. |

It can also be used behind a service when its requirements fit. What matters is the access and write pattern, not the "web" or "local" label by itself.

## 3. Selection criteria and limitations

The following criteria combine the official guidance with recommendations of this corpus:

- Consider it when the data is accessible from the application and a shared server is not needed.
- Value its simplicity of distribution, operation and recovery.
- Compare it with client-server systems if many processes need to write at the same time.
- Avoid direct access to the same file from multiple machines over network file systems without analyzing their guarantees.

SQLite allows concurrent readers but serializes writes to a database. Journal modes can improve how readers and a writer coexist without turning it into an engine with multiple simultaneous writers. [Concurrency criteria](https://www.sqlite.org/whentouse.html).

## 4. Standards, conventions and tools

References must capture the engine's specifics:

- The SQLite SQL dialect.
- The project's naming and migration conventions.
- Type policy and use of STRICT tables where appropriate.
- Enabling and checking foreign keys.
- The selected driver, configuration and backup tools.

**STRICT tables** apply stricter type rules than the usual mode. [Strict tables](https://www.sqlite.org/stricttables.html). Foreign keys must be checked and enabled per connection depending on the configuration; do not rely on them being active by default. [Foreign keys](https://www.sqlite.org/foreignkeys.html).

## 5. Best practices

These recommendations support integrity and recovery:

- Keep transactions short and handle write waits or conflicts.
- Use parameterized queries and verifiable constraints.
- Record migrations and check differences with other engines.
- Protect the file with operating system permissions.
- Use a backup procedure consistent with the database's activity.
- Test restores and do not assume that copying a single file during writes is enough.

A **consistent backup** represents a recoverable state of the data. SQLite provides online backup mechanisms; they must be selected based on the application and its driver. [Backup API](https://www.sqlite.org/backup.html).

## 6. Integration with other technologies

A **driver** lets you use SQLite from the application's language. An ORM can make queries easier, but it must respect the engine's capabilities and constraints.

Tests run with SQLite do not automatically prove that the migrations, concurrency or types of another production database system will work. If different engines are used, representative checks are required in both environments.

## 7. Decisions for the technical document

A **technical decision** must specify location, version, access, concurrency, types, foreign keys, migrations and backups.

The limits that would justify changing engines, and how the data would be preserved, will be documented. The official references support the capabilities; the selection must be based on the expected load and operation, not only on how easy it is to start with.
