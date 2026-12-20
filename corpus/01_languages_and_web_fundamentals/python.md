# Python

| Field | Information |
|---|---|
| Category | Programming language |
| Scope | Applications, automation, data and artificial intelligence |
| Reference | Python 3; check compatibility of the chosen version |
| Review date | November 4, 2026 |

## 1. Definition and characteristics

**Python is a general-purpose, high-level programming language** that organizes programs through functions, classes and modules. A module is an importable unit of code, usually a `.py` file.

Its main characteristics are readable syntax, dynamic typing, the standard library and an ecosystem of external packages. Dynamic typing means that objects have types that are checked when operations run. [Official tutorial](https://docs.python.org/3.13/tutorial/).

**Type annotations** are hints about the expected data. They help document and analyze the code, but they do not automatically validate values at runtime. [Typing reference](https://docs.python.org/3/library/typing.html).

## 2. Capabilities and role in a solution

Python can implement standalone components or coordinate other systems. Specialized capabilities usually require additional libraries.

| Scope | Possible role |
|---|---|
| Applications and services | Business rules, APIs, command-line tools and interfaces. |
| Automation | File processing and task coordination. |
| Data and science | Transformation, analysis, visualization and numerical computing. |
| Machine learning | Data preparation, training, evaluation and inference with specialized frameworks. |
| Assistants | Integration of models, conversations and document retrieval. |

Choosing Python does not determine the architecture, interface, database or AI model.

## 3. Selection criteria and limitations

The following criteria are guidance from this corpus and must be checked against the requirements.

| Situation | Selection criterion |
|---|---|
| Suitable libraries and an experienced team | Python can make development and maintenance easier. |
| Integration of data, models and services | Assess compatibility, formats and coordination cost. |
| Intensive computation | Measure performance and consider optimized libraries and specialized resources. |
| Running in a browser or a constrained device | Check whether another technology is needed for that component. |
| Experiments and models | Record environment, data and parameters; a seed alone does not guarantee full reproducibility. |

**Asynchronous programming** organizes tasks to make use of waiting time, such as network calls. It does not by itself speed up intensive computation. [asyncio reference](https://docs.python.org/3.13/library/asyncio.html).

## 4. Standards, conventions and tools

A **convention** is a development agreement. Applicable references include:

- Style: [PEP 8](https://peps.python.org/pep-0008/).
- Docstrings: [PEP 257](https://peps.python.org/pep-0257/).
- Annotations: the Python type system.
- Linting and formatting: [Ruff](https://docs.astral.sh/ruff/).
- Testing: [unittest](https://docs.python.org/3.13/library/unittest.html).

Style guides are not syntax requirements. The tools, enabled rules and exceptions are project decisions.

## 5. Best practices

**Best practices** are recommendations that reduce recurring problems. This corpus proposes:

- Separate responsibilities into functions and modules to make testing and reuse easier.
- Validate inputs and handle specific errors to detect failures without hiding them.
- Declare dependencies and configuration so the environment can be rebuilt.
- Keep credentials out of the code and the logs.
- Test normal cases, edge cases and errors; evaluate models separately when they exist.
- Avoid adding frameworks to processes that a simpler organization can handle.

## 6. Integration with other technologies

**Integration** coordinates components through data contracts and responsibilities. Python can connect to interfaces, databases, scientific libraries and external services.

Formats, authentication, timeouts and error handling must be defined. For intensive workloads, memory, CPU, GPU and the cost of transferring data must also be checked. Compatibility depends on versions and the environment, not only on the language.

## 7. Decisions for the technical document

A **technical decision** is an explicit choice about the solution. If Python is adopted, its responsibilities, version, libraries, organization, conventions, validation, tests and runtime resources will be specified. For experiments, traceability and reproducibility criteria will be added.

The version must be checked against its [official maintenance status](https://devguide.python.org/versions/). Decisions without enough evidence will be marked as pending. The linked sources support the characteristics; the selection criteria are recommendations of this corpus.
