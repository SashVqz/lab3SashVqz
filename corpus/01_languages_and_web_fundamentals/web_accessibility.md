# Web Accessibility

| Field | Information |
|---|---|
| Category | Web quality and interaction |
| Scope | Websites, applications, tools and web content |
| Reference | WCAG 2.2, WAI and ARIA practices; define scope and level |
| Review date | November 5, 2026 |

## 1. Definition and characteristics

**Web accessibility is the ability of people, including people with disabilities, to perceive, understand and use web content and functionality**. It affects structure, interaction, content and behavior, not just appearance.

**Assistive technologies** are tools that make access easier, such as screen readers or alternative input systems. An interface must provide information and operations that these mechanisms can interpret.

The **WCAG** are W3C guidelines with testable success criteria, organized around content that is perceivable, operable, understandable and robust. Their A, AA and AAA levels group conformance requirements. [WCAG 2.2](https://www.w3.org/TR/WCAG22/).

## 2. Capabilities and role in a solution

Accessibility adds design and verification criteria to any web interface, regardless of the language or framework.

| Need | Aspect to address |
|---|---|
| Access to information | Understandable structure and appropriate alternatives. |
| Operation | Controls usable through different input mechanisms. |
| Forms | Labels, instructions and errors that can be interpreted. |
| Dynamic changes | States and results communicated without disorienting the user. |

These decisions also affect data dashboards, assistants and process execution tools. A correct response can be unusable if it cannot be found, read or activated with the user's own mechanisms.

## 3. Adoption criteria and limitations

The following criteria are recommendations of this corpus:

- Define requirements from the design stage and test complete user journeys.
- Select libraries based on their actual behavior, not on a commercial accessibility label.
- Identify external content and components that limit the intended conformance.
- Set priorities according to users and tasks, while keeping the conformance target explicit.

A passing result from an automated tool does not by itself demonstrate full accessibility. Human checks are needed and, when possible, participation of users with different needs. [Accessibility evaluation, WAI](https://www.w3.org/WAI/test-evaluate/).

## 4. Standards, conventions and tools

The references have different scopes and should be used together:

- WCAG 2.2 and the selected conformance level.
- HTML semantics and the behavior of native controls.
- WAI-ARIA and its practices guide for components that need it.
- Automated tools, keyboard testing and selected assistive technologies.
- The project's conventions for content, messages and navigation.

**ARIA is a set of roles, states and properties that communicates semantics to assistive technologies**. It does not add keyboard interaction by itself or turn an element into a complete control. Native HTML should be preferred when it covers the need. [ARIA practices](https://www.w3.org/WAI/ARIA/apg/practices/read-me-first/).

## 5. Best practices

These recommendations turn the design into observable behavior:

- Keep a heading hierarchy and understandable control names.
- Associate labels, instructions and errors with their fields.
- Preserve a logical navigation order and a visible focus.
- Avoid conveying information through color alone.
- Test zoom, different screens and content of varying length.
- Provide appropriate alternatives for visual or audio information.
- Review dialogs, page changes and updates so the user does not lose their place.

**Focus** identifies the element that receives keyboard interaction. Managing it requires keeping continuity and avoiding unexpected jumps. Forms must make it easy to detect and correct errors, not just indicate that they exist. [WAI forms tutorial](https://www.w3.org/WAI/tutorials/forms/).

## 6. Integration with other technologies

An **accessible component** combines semantics, behavior and presentation that are appropriate in its context. Using React, Vue or another framework does not guarantee those properties.

Dynamic content requires coordinating the interface, network states and messages. A generated conversation must keep its structure, let users review responses and communicate changes without unnecessary continuous announcements. Third-party libraries and content must be included in the evaluation of the user journeys where they appear.

## 7. Decisions for the technical document

A **technical decision** must set the guidelines version, level, scope, user journeys, components, tests and owners.

Known limitations and the evidence needed to verify improvements will also be recorded. Adopting a guideline must not be confused with having demonstrated conformance. The linked sources support criteria and methods; the choice of tools and priorities is a project decision.
