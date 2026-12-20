# SQL

| Field | Information |
|---|---|
| Category | Data definition and query language |
| Scope | Relational persistence, analysis and transformation |
| Reference | SQL and the database system's dialect; verify version and driver |
| Review date | November 4, 2026 |

## 1. Definition and characteristics

**SQL is a language used to define structures, query and modify data in database systems**. Its approach is mainly declarative: you express the desired result and the database system decides how to obtain it.

A **query** requests information according to conditions. A **join** relates rows from tables using criteria. An **aggregation** summarizes sets of rows, for example through counts. [Introduction to SQL](https://www.postgresql.org/docs/current/tutorial-sql.html) and [joins between tables](https://www.postgresql.org/docs/current/tutorial-join.html).

Database systems implement dialects and extensions. Knowing SQL does not mean that any statement is portable without changes between PostgreSQL, SQLite, MySQL or other engines.

## 2. Capabilities and role in a solution

SQL lets you work close to the storage when the operation can be expressed as queries.

| Need | Possible role |
|---|---|
| Structure | Define tables and constraints. |
| Querying | Select, filter, join and sort information. |
| Modification | Insert, update and delete data. |
| Analysis | Summarize data and prepare working datasets. |

SQL can take part in services, reports or data preparation for models. It does not replace every application process, nor does it imply that all information must be copied into memory to analyze it.

## 3. Selection criteria and limitations

These recommendations of this corpus guide its use:

- Prefer queries when filtering, joining or aggregation can be solved efficiently in the engine.
- Compare direct SQL and an ORM based on complexity, control and maintainability.
- Review compatibility when a change of database system is foreseen.
- Measure critical queries with representative volumes.

An **index** is an auxiliary structure that can speed up certain lookups at the cost of space and maintenance. A query result has no guaranteed order without an explicit sort. [Result ordering](https://www.postgresql.org/docs/current/queries-order.html).

`NULL` represents the absence of a value or an unknown value. It must not be treated as an empty string or as zero; conditions must account for its semantics.

## 4. Standards, conventions and tools

References must indicate which part is portable and which depends on the product:

- The SQL standard and the documentation of the chosen dialect.
- Conventions for names, aliases, formatting and units.
- Query parameters handled by the driver.
- The engine's constraints and transactions.
- The selected plan analysis and migration tools.

There is no mandatory universal style for capitalization or statement layout. The project's conventions must improve readability and review without being confused with syntax requirements.

## 5. Best practices

These recommendations aim to preserve security, integrity and performance:

- Separate statements and values through parameters.
- Limit dynamic identifiers to allowed options instead of accepting arbitrary text.
- Request only the data needed and set limits where appropriate.
- Check for row multiplication and duplicates in joins.
- Group related modifications in appropriate transactions.
- Check filters before operations that modify large sets.
- Review plans and tests before adding indexes or rewriting queries.

**SQL injection** happens when input alters the intended structure of a query. Parameterizing values is a fundamental defense; it does not automatically make any dynamic construction safe. [OWASP prevention guide](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html).

## 6. Integration with other technologies

A **driver** connects the application's language to the engine and carries queries and parameters. It must define connections, transactions, errors and type mapping.

An ORM can generate SQL, but its queries must be analyzable. The design must take into account monetary amounts, dates, missing values and numeric precision. Concurrent operations require understanding the database system's isolation so as not to assume a consistency the chosen configuration does not provide.

## 7. Decisions for the technical document

A **technical decision** must specify the engine, dialect, access strategy, conventions, critical queries, indexes and transactional boundaries.

Permissions, validation, migrations and tests will also be documented. The official sources show specific mechanisms; the design criteria are recommendations of this corpus and must be checked with representative data and load.
