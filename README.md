# Employment Hero Product Knowledge Store

This repository is the **central source of truth for product domain knowledge** at Employment Hero.
It stores context files owned by POs and PMs that get injected into the PO workspace, giving Claude and other AI agents the domain knowledge they need to produce high-quality specs, plans, and stories.

---

## Why This Structure?

AI agents have a limited context window. Loading every knowledge file for every task wastes tokens and degrades output quality. This repo uses a **progressive disclosure** pattern:

```
knowledge/
    KNOWLEDGE.md          ← master index (always loaded)
    shared/               ← cross-family concepts (glossary, standards)
    {family-name}/
        _index.md         ← family overview + file listing (loaded on demand)
        concepts.md       ← what the domain is and its core vocabulary
        features.md       ← what exists today
        decisions.md      ← why things are built the way they are
        {topic}.md        ← additional topic files as needed
```

**The resolution order:**

1. Agent loads `KNOWLEDGE.md` to get a map of all families and shared files.
2. Agent reads `_index.md` for the relevant family to understand what each file covers — *without opening every file*.
3. Agent opens only the files it needs for the current task.

This means:
- **One concept per file** — surgical reads, no irrelevant context loaded.
- **Index files describe contents** — the agent can decide relevance before opening.
- **Frontmatter tags** — enable filtering by family, topic, or recency.
- **`decisions.md` per family** — captures *why*, not just *what* — highest value for PO planning and preventing repeated debates.

---

## Repository Structure

```
knowledge/
    KNOWLEDGE.md                    ← master index
    shared/
        glossary.md                 ← company-wide terminology
        product-overview.md         ← overview of all EH product pillars
    {family-name}/
        _index.md                   ← family overview + file listing
        concepts.md                 ← domain concepts and mental models
        features.md                 ← current feature set and known gaps
        decisions.md                ← product and architectural decisions + rationale
        {topic}.md                  ← additional topic files (pricing, integrations, etc.)
    example/
        _index.md                   ← worked example of a family folder
        concepts.md
        features.md
        decisions.md
```

---

## Contribution Guidelines for POs and PMs

### When to contribute

- A new product family or domain is being established.
- A significant decision was made that future work needs to know about.
- You answered the same question to an engineer or AI twice — the third answer belongs in this repo.
- Features shipped that aren't captured in `features.md`.
- A term is being used inconsistently across specs — add it to `shared/glossary.md`.

### How to add a new family

1. Create a new folder: `knowledge/{family-name}/`
2. Copy the `example/` folder contents into it.
3. Fill in each file following the templates and examples.
4. Add a row for the new family to `knowledge/KNOWLEDGE.md`.

### How to update an existing file

1. Open the relevant file in the family folder.
2. Make your changes.
3. Update the `last-updated` date in the frontmatter.
4. Commit with a message describing what changed and why (e.g. `docs(autopay): add decision on pay case immutability`).

### File writing principles

| Principle | What it means in practice |
|-----------|--------------------------|
| **One concept per file** | If you find yourself writing "and also..." in a heading, split the file. |
| **Describe, don't instruct** | Knowledge files explain what is true, not what AI should do. |
| **Why over what** | `decisions.md` is the most important file — always explain the rationale. |
| **Current state only** | Do not document planned features here; use Jira/Confluence for that. |
| **Plain English** | Write for a new PO joining the team, not an engineer. |

### Frontmatter

Every file must have frontmatter at the top:

```yaml
---
family: {family-name}      # e.g. autopay, hr, payroll
last-updated: YYYY-MM-DD   # date of last meaningful change
tags: [tag1, tag2]         # searchable topics, e.g. [compliance, australia, payroll]
---
```

### What does NOT belong here

- Feature specs or user stories → use Confluence (via `/prod-publish`)
- Jira ticket details → link to Jira instead
- Engineering implementation details → those live in code and ADRs
- Temporary or in-progress thinking → use your workspace `specs/` folder

---

## Using This Repo with the PO Workspace

The PO workspace (`/prod-new`) automatically injects relevant knowledge files when you start working on a feature. The agent follows this resolution order:

1. Reads `KNOWLEDGE.md` to understand the domain map.
2. Identifies which families are relevant to the feature.
3. Reads `_index.md` for each relevant family.
4. Opens specific topic files as needed.

The better your knowledge files are, the better your specs will be.

---

## Worked Example

See [`knowledge/example/`](knowledge/example/_index.md) for a fully annotated example of how to structure a family folder, including templates for `concepts.md`, `features.md`, and `decisions.md`.
