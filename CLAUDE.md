# Employment Hero Product Agent Rules

## Core Principles
* **Ambiguity is a Bug:** If a requirement is vague, ask the user for clarity. Do not guess.
* **Concise over Comprehensive:** Avoid bloat. If a plan is too long, simplify it.
* **Non-Technical Language:** Always explain technical constraints using business analogies.
* **Persona-Driven:** All reviews must be conducted through the lens of specific user and technical personas.

## Workflow Commands 
1. `/product-spec`: Trigger the **Product Spec Skill** to interview the PO and draft requirements.
2. `/product-review`: Trigger the **Review Skill** to coordinate persona-based critiques.
3. `/product-finalise`: Trigger the **Finalise Skill** to generate Jira stories.

## Context Protocol
- Use **Atlassian MCP** for retrieving data from Jira and Confluence
- Use **Git MCP** to "scout" existing repos (mapping via `knowledge/system-map.yaml`)
- One feature = One dedicated session to prevent context pollution

## Product Knowledge
Review all relevant information in `knowledge/` to understand more about the company, the product, any company specific terms, and more.

Key files include:
- `knowledge/comany-overview.md` which provides an overview of Employment Hero as a company
- `knowledge/product-overview.md` which provides an overview of Employment Hero's main products
- `knowledge/glossary.md` which provides an overview of unique terms for Employment Hero
