# Docker and containers

| Field | Information |
|---|---|
| Category | Packaging and execution |
| Scope | Applications, services and data processes |
| Reference | Docker documentation; check platform and edition |
| Review date | November 4, 2026 |

## 1. Definition and characteristics

**Docker is a set of tools for building, distributing and running applications through containers**. A container runs processes with defined isolation and resources. An image is the package from which those containers are created.

Containers share the kernel of the system that runs them; they are not equivalent to full virtual machines. On certain desktop systems there may be an intermediate virtual machine. Isolation requires configuration and is not an absolute security guarantee. [What is a container](https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-a-container/).

A **Dockerfile** describes how to build an image. It does not replace the application's dependency declaration, nor does it guarantee a reproducible build by itself.

## 2. Capabilities and role in a solution

Docker can reduce packaging differences and make components easier to run.

| Need | Possible contribution |
|---|---|
| Development | Environments with defined dependencies. |
| Testing | Auxiliary services and controlled runs. |
| Distribution | Identifiable images for different stages. |
| Processing | Running jobs with known libraries and configuration. |

Docker Compose lets you describe several services, networks and volumes. It can make coordinating them easier, but it does not guarantee high availability or automatic distributed scaling. [Compose documentation](https://docs.docker.com/compose/).

## 3. Selection criteria and limitations

These guidelines are recommendations of this corpus:

- Consider it if installation and differences between environments cause significant problems.
- Assess its usefulness when several services must run in a coordinated way.
- Compare it with a virtual environment or native execution for simple processes.
- Check system, architecture and accelerator compatibility where relevant.

An image does not necessarily contain all the data, secrets or drivers of the host machine. GPU workloads require proper support from the environment. Packaging an application does not automatically fix vulnerabilities, bugs or outdated dependencies.

## 4. Standards, conventions and tools

References must define how to build and operate the images:

- Dockerfile syntax and Compose configuration.
- Versioning of images and dependencies.
- Conventions for services, networks, volumes and registries.
- The selected image scanning and build controls.
- Update policy and provenance of base images.

A **tag** identifies an image reference that can change; a **digest** identifies a specific content. The policy must balance traceability and security updates. [Building best practices](https://docs.docker.com/build/building/best-practices/).

## 5. Best practices

These recommendations reduce exposure and operational complexity:

- Select maintained base images and only the dependencies needed.
- Avoid putting credentials into layers, files or build history.
- Run with limited permissions where possible.
- Define resource limits and how stop signals are handled.
- Separate persistent data from the container lifecycle.
- Check the real health of the service, not just that a process exists.
- Rebuild and verify images when dependencies change.

Small images can reduce attack surface and transfer size, but they must keep what is needed to run and diagnose the service. [Docker recommendations](https://docs.docker.com/build/building/best-practices/).

## 6. Integration and persistence

A **volume** is a storage mechanism managed outside the container's writable layer. It can keep data when the container is replaced, but it is not a backup by itself. [Volumes](https://docs.docker.com/engine/storage/volumes/).

The integration must define ports, networks, configuration, secrets and data. Publishing a port exposes a service according to the host's configuration; it must not be assumed that a container protects it. Databases require consistent backup and restore procedures.

## 7. Decisions for the technical document

A **technical decision** must justify containers and identify images, versions, build, resources, storage and networks.

Testing, updates, permissions and deployment will be specified. The benefits depend on the whole procedure; Docker alone does not guarantee unlimited portability or reproducible experiments. The official sources support the mechanisms, and adoption decisions belong to the project.
