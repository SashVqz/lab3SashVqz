# HTML and CSS

| Field | Information |
|---|---|
| Category | Markup and presentation languages |
| Scope | Web documents and interfaces |
| Reference | HTML Living Standard and CSS modules; check browsers |
| Review date | November 4, 2026 |

## 1. Definition and characteristics

**HTML is a markup language that describes the structure and meaning of web content**. Its elements represent headings, paragraphs, links, forms and other parts of the document. [HTML Standard](https://html.spec.whatwg.org/multipage/).

**CSS is a language that defines how documents are presented**, including layout, typography, color and spacing. The cascade is the mechanism that determines which declarations apply when several rules compete. [W3C CSS reference](https://www.w3.org/Style/CSS/Overview.en.html).

HTML and CSS do not replace a programming language for business rules. They provide structure and presentation, although they can be used together with templates or components that generate the document.

## 2. Capabilities and role in a solution

These technologies are the foundation of many interfaces, regardless of the server-side language.

| Need | Contribution |
|---|---|
| Information | Structured documents, instructions and results. |
| Basic interaction | Forms and controls with native behavior. |
| Presentation | Layout and visual consistency. |
| Different screens | Content adapted to the available space. |

**Responsive design** adapts the layout to the characteristics of the device and the content. It is not just about shrinking things: it must preserve reading, navigation and operability. [Responsive design on MDN](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Responsive_Design).

## 3. Selection criteria and limitations

The following criteria are recommendations of this corpus:

- Use HTML and CSS when the output must be viewed or operated in a browser.
- Consider static pages or templates when the interaction does not require a component framework.
- Add JavaScript when additional behavior is needed, without replacing native controls unnecessarily.
- Do not add a web interface to processes that only need automated or command-line execution.

Visual presentation does not guarantee accessibility. A page can look right and still be hard to use with a keyboard or assistive technologies. Nor should it be assumed that every browser supports any recent CSS property.

## 4. Standards, conventions and tools

The references separate platform requirements from organizational agreements:

- WHATWG HTML Living Standard.
- W3C CSS modules and levels.
- WCAG 2.2 as the accessibility reference when adopted.
- Markup validation and CSS analysis with selected tools.
- Naming and style organization conventions defined by the team.

A class naming convention is not a browser standard. The guidelines of a visual framework do not replace HTML semantics either. [Content structuring guide](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content).

## 5. Best practices

These recommendations favor understandable and maintainable interfaces:

- Choose elements for their meaning, not just their appearance.
- Associate labels with controls and keep a consistent heading hierarchy.
- Keep focus and interaction states visible.
- Avoid relying on color alone to convey information.
- Test long text, zoom, different widths and keyboard navigation.
- Reuse spacing, color and typography decisions without adding contradictory rules.
- Avoid rigid layouts that hide content when its size changes.

These guidelines complement, but do not replace, an accessibility evaluation of the complete product.

## 6. Integration with other technologies

A **template** combines a predefined structure with data to generate content. HTML and CSS can be produced from a server or from interface libraries.

Integration must control how external content is handled. Escaping text prevents it from being interpreted as markup; allowing HTML requires a specific policy. Forms need server-side validation when they submit operations or protected data, even if the browser already checks some fields.

## 7. Decisions for the technical document

A **technical decision** must define page generation, browsers, responsive design, style organization and accessibility requirements.

Additional components, visual tests and handling of external content will also be decided. The linked sources establish platform features; the choice of visual libraries and conventions is a project decision justified by its needs.
