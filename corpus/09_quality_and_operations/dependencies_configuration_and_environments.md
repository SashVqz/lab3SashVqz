# Dependencies, configuration and environments

| Field | Information |
|---|---|
| Category | Quality and operations |
| Scope | Application development, data processing and AI |
| Reference | Reproducible management of tools, libraries and configuration |
| Review date | November 5, 2026 |

## 1. Definition and characteristics

A dependency is an external component needed to develop or run a project. It can be direct, added explicitly, or transitive, required by another dependency. Configuration is the set of values that adapts the application's behavior to a context.

An environment is the combination of tools, versions, resources and configuration in which the software runs. Distinguishing development, testing and production lets access and resources be adapted while keeping conditions comparable enough.

## 2. Capabilities and role in a solution

Managing dependencies and environments makes it possible to rebuild installations, diagnose differences and update components in a controlled way. It is relevant for web services, automation tools, experimentation and model training.

A Python virtual environment isolates packages from other Python environments; it is not by itself a security barrier against the operating system. The [Python Packaging guide to virtual environments](https://packaging.python.org/en/latest/guides/installing-using-pip-and-virtual-environments/) describes how to use them to separate installations.

Reproducibility can also depend on the operating system, native libraries, hardware and external services. In AI, data, models and parameters must be considered in addition to the code.

## 3. Selection criteria and limitations

The mechanism must fit the language and the distribution method. A small tool may need a simple setup; a service deployed by several people requires tighter control over versions and installation.

A lock file records a specific resolution of dependencies. It is not the same as a list of allowed ranges, and it does not guarantee that two platforms run everything identically. In Node.js, [package-lock.json](https://docs.npmjs.com/cli/v11/configuring-npm/package-lock-json/) records the tree resolved by npm.

Pinning versions reduces variation, but it does not prevent vulnerabilities or remove the need to update. Freezing the environment indefinitely can make it harder to maintain.

## 4. Standards, conventions and tools

The project must choose a consistent way to declare, resolve and update dependencies. The relevant references are:

- Official metadata and formats of the ecosystem used.
- A lock file when the tool and the project require it.
- Semantic versioning when the provider adopts it.
- Separation between configuration and code.
- Management of secrets and privileges per environment.

[Semantic versioning](https://semver.org/) expresses conventions about changes to a public API through major, minor and patch versions. It does not guarantee that every library applies it correctly, nor does it replace upgrade testing.

## 5. Best practices

The installation must be reproducible from versioned files and a documented procedure. Required dependencies must be declared, abandoned ones removed, and updates reviewed with tests proportionate to the risk.

Configuration must be validated when the service starts. Secret values require controlled storage and distribution; a `.env` file is a configuration option, not a guarantee of confidentiality. Production credentials must not be reused in development or committed to the repository.

Experiments that need repeatability must record data and model versions, parameters and execution conditions. Setting a seed can help, but it does not guarantee determinism across all operations and platforms.

## 6. Integration with other technologies

Containers can package part of the environment, while continuous integration verifies installations and changes. Django, FastAPI, Flask or Node.js configurations should follow a common approach to validation and access to secrets.

The versions of the driver, the data server and the client libraries must be compatible; updating one piece in isolation can affect the whole.

## 7. Decisions for the technical document

The proposal must set languages, compatible versions, dependency tools, locking, environments and configuration. It will include secret management, updates and rebuilding. In data or AI processes it will also identify the artifacts and conditions that must be kept to reproduce results with the required degree of precision.
