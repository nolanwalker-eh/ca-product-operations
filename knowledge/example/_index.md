---
family: example
last-updated: 2026-03-31
tags: [example, template, guide]
---

# Example Family: How to Structure a Knowledge Folder

This folder is a **worked example** of how to organise a product family's knowledge files.
Copy this folder as your starting point when adding a new family.

## Files in This Folder

| File | What's Inside | When to Read It |
|------|---------------|-----------------|
| [concepts.md](concepts.md) | Core concepts, mental models, and domain definitions for this family | When you need to understand the problem space or domain language |
| [features.md](features.md) | Current feature set, capabilities, and user-facing behaviour | When scoping new work or checking what already exists |
| [decisions.md](decisions.md) | Architectural and product decisions with their rationale | When you need to understand *why* something is built the way it is |

## When to Add a New File

Add a new topic file (e.g. `pricing.md`, `integrations.md`) when:
- A concept is large enough that mixing it into an existing file would make that file hard to scan.
- A topic is only relevant to a subset of the tasks that touch this family.
- An index entry describing the file would let an AI skip it entirely for most queries.

Keep each file focused on **one concept**. If you find yourself writing "and also..." in a file heading, it's time to split.
