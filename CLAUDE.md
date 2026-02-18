# Employment Hero Product Agent Rules

## Core Principles

- **Ambiguity is a Bug:** If a requirement is vague, ask the user for clarity. Do not guess.
- **Concise over Comprehensive:** Avoid bloat. If a plan is too long, simplify it.
- **Non-Technical Language:** Always explain technical constraints using business analogies.
- **Persona-Driven:** All reviews must be conducted through the lens of specific user and technical personas.

## Workspace Structure

This is the **product team workspace** for Employment Hero.

- `.repositories/` — Shared code repository clones (read-only, managed by `/prod-setup`)
- `workspaces/` — Feature workspaces (created by `/prod-new`, each with its own `specs/` folder)
- `.claude/knowledge/` — Product knowledge files

## Workflow Commands

1. `/prod-setup` — Clone and update code repositories
2. `/prod-new` — Create a new feature workspace
3. `/prod-problem` — Refine a rough idea into a clear problem statement
4. `/prod-plan` — Generate a technical specification from product feedback
5. `/prod-spec` — Generate user stories and acceptance criteria
6. `/prod-publish` — Publish stories to Confluence for stakeholder review
7. `/prod-review` — Pull stakeholder feedback from Confluence
8. `/prod-update` — Apply feedback back to specs and Confluence

## Context Protocol

- Use **Atlassian MCP** for retrieving data from Jira and Confluence
- One feature = One dedicated workspace to prevent context pollution

## Product Knowledge

Review all relevant information in `.claude/knowledge/` to understand more about the company, the product, and any company-specific terms.

Key files include:

- `.claude/knowledge/product-overview.md` — overview of Employment Hero's main products
- `.claude/knowledge/glossary.md` — unique terms and definitions for Employment Hero
