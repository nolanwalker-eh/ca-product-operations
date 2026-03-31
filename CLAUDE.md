# Employment Hero Product Knowledge Store — AI Agent Rules

## Purpose

This repository is the central store for product domain knowledge. It is injected into the PO workspace to give AI agents the context they need to produce high-quality specs, plans, and user stories.

## Knowledge Resolution Order

When answering a product question or generating a spec, always follow this order:

1. Read `knowledge/KNOWLEDGE.md` — get the map of all families and shared files.
2. Identify which families are relevant to the task.
3. Read `{family}/_index.md` — understand what each file covers *before* opening files.
4. Open only the specific topic files needed.

Never load all files. Use the index files to decide relevance first.

## Repository Structure

```
knowledge/
    KNOWLEDGE.md                  ← master index (always read first)
    shared/                       ← cross-family concepts
    {family-name}/
        _index.md                 ← family overview + file listing
        concepts.md               ← domain concepts and vocabulary
        features.md               ← current feature set and gaps
        decisions.md              ← why things are built the way they are
        {topic}.md                ← additional topic files
    example/                      ← worked example and templates
```

## Core Principles

- **Ambiguity is a Bug:** If a requirement is vague, ask for clarity. Do not guess.
- **decisions.md is the highest-value file** — always read it when available for a relevant family.
- **Shared knowledge applies everywhere** — always load `shared/glossary.md` for terminology.
- **One concept per file** — if a file feels too broad, flag it for the PO to split.

## Contributing

See the [README](README.md) for full contribution guidelines.
