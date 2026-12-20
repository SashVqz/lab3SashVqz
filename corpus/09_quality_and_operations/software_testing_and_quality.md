# Software testing and quality

| Field | Information |
|---|---|
| Category | Verification and maintenance |
| Scope | Applications, services, data processes and AI systems |
| Reference | Risk-based strategy; tools depending on the technology |
| Review date | November 4, 2026 |

## 1. Definition and characteristics

A **software test is a check of a system's behavior against an expected result or property**. Quality also includes aspects such as maintainability, security and fitness for the needs.

A **regression** is the loss of a valid behavior after changes are introduced. Automation makes it possible to repeat checks, but its usefulness depends on them detecting relevant failures and having correct expectations.

Tests do not prove the absolute absence of defects. They must provide enough evidence for the product's risks and decisions, without confusing the number of checks with quality.

## 2. Capabilities and role in a solution

Test levels cover different boundaries:

| Type | What it checks |
|---|---|
| Unit | A small operation with controlled dependencies. |
| Integration | Collaboration between components, services or storage. |
| Contract | Compatibility of the operations and data exchanged. |
| End-to-end | A representative flow through the whole system. |
| Performance or security | Properties under defined conditions and threats. |

The selection depends on the solution. A process without an interface does not need browser tests. An application with a database requires checking aspects that a storage mock might not represent.

## 3. Selection criteria and limitations

These criteria are recommendations of this corpus:

- Prioritize critical rules, permissions, integrity and failures that would be costly.
- Use fast checks for operations that can be isolated and integration tests for real boundaries.
- Reserve end-to-end flows for important behaviors, avoiding unnecessary repetition.
- Measure the suite's duration and stability so it can be used regularly.

**Coverage** measures which parts of the code run during tests; it does not prove that the expectations are complete. A **test double** replaces a dependency to control its behavior. Overusing them can hide real incompatibilities.

## 4. Conventions and tools

References must fit the language and the interface:

- Python: unittest or [pytest](https://docs.pytest.org/en/stable/explanation/goodpractices.html).
- Browser: tools such as [Playwright](https://playwright.dev/docs/best-practices).
- API: contract and operation checks.
- Static analysis, formatting and code review as complementary controls.
- Test data, names and acceptance criteria defined by the team.

A **fixture** prepares test data or resources. It must keep a known state and clean up the resources it creates. Tools alone do not determine which scenarios are relevant.

## 5. Best practices

These recommendations aim for stable, useful evidence:

- Link each check to a requirement, risk or known defect.
- Include boundaries, invalid input and failing dependencies.
- Keep tests from depending on their order or on shared mutable data.
- Check observable behavior, not internal details with no contractual value.
- Control time, randomness and external services when necessary.
- Avoid arbitrary waits in interfaces and use observable conditions.
- Investigate flaky tests; rerunning them until they pass does not fix the cause.

Playwright recommends checking visible results and keeping tests independent. These guidelines apply to browser tests; they are not an obligation to use that tool. [Best practices](https://playwright.dev/docs/best-practices).

## 6. Integration with data and models

**Model evaluation** measures a model's behavior on defined data and criteria. It complements the tests of the program that runs it.

Data used to tune decisions must be kept separate from data held out to estimate final results. **Data leakage** occurs when information that is not legitimately available influences training or evaluation. [Common pitfalls in scikit-learn](https://scikit-learn.org/stable/common_pitfalls.html).

In text generation it is advisable to evaluate criteria and properties rather than always requiring an exact match. Cost, latency and quality limits must be identified separately and recorded with versions and configuration.

## 7. Decisions for the technical document

A **technical decision** must specify risks, test levels, tools, data, environments and acceptance criteria.

Execution, owners and the evidence needed to accept changes will also be established. The sources describe tool practices; the overall strategy is a recommendation of this corpus that must be adapted to the system and the consequences of its failures.
