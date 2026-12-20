# Entity-relationship modeling and relational design

| Field | Information |
|---|---|
| Category | Data modeling |
| Scope | Structured information and relational persistence |
| Reference | Modeling principles; constraints of the selected engine |
| Review date | November 4, 2026 |

## 1. Definition and characteristics

**Entity-relationship modeling is a technique for describing the concepts of a domain, their properties and their associations**. An entity represents an identifiable concept; an attribute describes a property; a relationship expresses an association.

**Cardinality** indicates how many instances can take part in a relationship. Optionality expresses whether that participation is required. Both must be defined to avoid reading a diagram ambiguously.

**Relational design** turns those needs into tables, columns, keys and constraints. A primary key identifies rows and a foreign key maintains references between tables. [Constraints in a relational database system](https://www.postgresql.org/docs/current/ddl-constraints.html).

## 2. Capabilities and role in a solution

The model lets the team discuss meaning and integrity before deciding on queries or interfaces.

| Level | What it defines |
|---|---|
| Conceptual | Entities, properties and relationships of the problem. |
| Logical | Tables, keys and representation rules. |
| Physical | Types, indexes and decisions specific to the database system. |

It can be applied to application data, processes, experiments or results. It does not assume an industry or a web interface. The model must reflect real rules, not just copy screens or API structures.

## 3. Selection criteria and limitations

The following guidelines are criteria of this corpus:

- Use it when entities, relationships and integrity rules are relevant.
- Match the level of detail to the size of the system and the decisions to be made.
- Identify many-to-many relationships that need an association table in the relational design.
- Compare document representations when the structure and the queries justify it.

**Normalization** organizes relations to reduce redundancy and modification anomalies. It is not simply splitting tables: it depends on the rules that relate their attributes. [Microsoft's introduction to normalization](https://learn.microsoft.com/en-us/office/troubleshoot/access/database-normalization-description).

**Denormalization** introduces deliberate redundancy. It should only be adopted when there is a measured need and a strategy to keep the copies consistent.

## 4. Conventions and tools

Conventions make the model readable and must not be confused with enforceable constraints:

- The selected entity-relationship notation and a legend of symbols.
- Consistent names for entities, attributes and associations.
- A data dictionary with meaning, units and allowed values.
- Criteria for identifiers, dates and optional data.
- Versioning of the diagram and of the implemented schema.

A drawn relationship does not guarantee integrity. It must be decided which rules will be expressed as database constraints and which will require additional logic.

## 5. Best practices

These recommendations avoid models that are visually clear but incomplete:

- Define each entity and distinguish current data from historical data.
- Record cardinality and optionality at both ends of each relationship.
- Avoid lists of concatenated values in a column to represent relationships.
- Identify uniqueness rules in addition to the primary key.
- Define what happens when a reference is deleted or changed.
- Review the model with representative operations and queries.
- Keep the design consistent with the applied migrations.

Integrity mechanisms have limits and differ between engines. Some rules spanning several rows need additional design; it must not be assumed that any condition can be enforced with a simple constraint. [Constraints and limits in PostgreSQL](https://www.postgresql.org/docs/current/ddl-constraints.html).

## 6. Integration with other technologies

A **physical schema** implements the model in a database system. An ORM can represent part of that schema through objects, but it does not replace relationship analysis or guarantee a correct implementation.

APIs and input models can use structures different from the tables. Transformation between representations must preserve identity, units and rules. Indexes are chosen based on queries and costs; they are not equivalent to conceptual relationships.

## 7. Decisions for the technical document

A **technical decision** must specify entities, relationships, keys, constraints, change history and deletion rules.

Normalization, exceptions and the mapping to the database system will also be documented. The level of detail must allow implementing and checking integrity. The linked sources illustrate fundamentals and mechanisms; the concrete structure comes from the system's requirements.
