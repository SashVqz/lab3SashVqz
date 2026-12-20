# Data access, ORM and migrations

| Field | Information |
|---|---|
| Category | Persistence integration |
| Scope | Applications and processes with structured data |
| Reference | Documentation of the chosen engine, driver and library |
| Review date | November 4, 2026 |

## 1. Definition and characteristics

**Data access is the set of operations through which a program reads or modifies persistent information**. A driver provides the connection to the engine and carries queries, parameters and results.

An **ORM, object-relational mapping, maps program objects to the structures of a relational database**. It can generate queries and coordinate changes, but it does not remove the need to understand SQL, constraints and transactions.

A **migration** is a versioned change to the schema or the data. It lets an existing installation evolve in a controlled order. [Django migrations](https://docs.djangoproject.com/en/5.2/topics/migrations/).

## 2. Capabilities and role in a solution

The access strategy determines how application rules and storage relate to each other.

| Option | Benefit and cost |
|---|---|
| Direct queries | Explicit control; requires maintaining queries and result mapping. |
| Query builder | Programmatic composition without necessarily adopting a full object model. |
| ORM | Reusable mappings and operations; can hide costs if queries are not reviewed. |

These options can be combined with clear boundaries. An ORM does not guarantee full portability across engines, and a direct query does not necessarily mean a worse design.

## 3. Selection criteria and limitations

The following criteria are recommendations of this corpus:

- Weigh how frequent repetitive operations are and how complex the queries are.
- Check compatibility with the engine, its types and its concurrency model.
- Consider the framework's tools if they reduce integration and maintenance work.
- Keep direct access where it provides necessary control and can be tested properly.

A **persistence session** coordinates operations and changes within a library. It is not a user session. Its lifecycle must match the work being done. SQLAlchemy, for example, distinguishes one session per thread and one asynchronous session per task. [SQLAlchemy sessions](https://docs.sqlalchemy.org/en/20/orm/session_basics.html).

## 4. Standards, conventions and tools

References should cover data, code and evolution:

- Types, queries and transactions of the database system.
- Conventions for models, names and relationships.
- Compatible access libraries, such as SQLAlchemy or the Django ORM.
- Ordered migrations kept under version control.
- Policy for destructive changes and recovery.

Automatic migration generators propose changes; they do not understand every design intention. Renames and transformations may require manual intervention. [Limits of autogeneration in Alembic](https://alembic.sqlalchemy.org/en/latest/autogenerate.html).

## 5. Best practices

These recommendations support consistency and controlled evolution:

- Define where transactions begin and end.
- Parameterize values and validate any dynamic part of a query.
- Review generated queries and avoid repeated access for each record.
- Close connections and do not share sessions across concurrent work without explicit support.
- Review migrations before applying them and test them against representative data.
- Separate schema changes from complex transformations when that makes failures easier to control.
- Prepare a recovery or corrective roll-forward; do not assume every change can be undone without loss.

The **N+1 problem** occurs when an initial query triggers another query for each retrieved item. It may require adjusting how relationships are loaded, while also avoiding fetching unnecessary information.

## 6. Integration with other technologies

A **repository** is an abstraction that groups the persistence operations relevant to the application. It can help separate rules from storage if it provides a useful boundary; wrapping every ORM call is not mandatory.

Persistent models and API contracts can differ. It must be controlled which fields are exposed, how types are represented and how errors are handled. A storage failure must not be reported as a successful operation.

## 7. Decisions for the technical document

A **technical decision** must specify the strategy, libraries, versions, connections, transactions, critical queries and migrations.

Testing, change deployment and recovery will also be defined. The sources describe specific mechanisms; the criteria for choosing an ORM, queries or repositories are recommendations of this corpus and must be justified by the workload and the team.
