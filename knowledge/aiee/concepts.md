---
family: aiee
last-updated: 2026-03-31
tags: [aiee, engineering-enablement, concepts, ai, developer-experience]
---

# AIEE — Concepts

## What Is AIEE?

AI Engineering Enablement (AIEE) is the internal platform and tooling discipline that embeds AI-assisted workflows into the day-to-day experience of Employment Hero's engineering teams. It sits within the Engineering Enablement squad and is responsible for both the tools engineers use and the standards that govern safe, consistent AI usage across the organisation.

AIEE is not a product sold to customers — it is an internal force multiplier for EH engineering teams.

## Key Concepts

### AI-Assisted Development Workflow

A structured loop in which an AI agent (typically Claude Code) helps an engineer or PO move from requirements to shipped code. The workflow includes: requirement gathering → technical planning → TDD implementation → self-review → PR creation.

**Why it matters:** Without a defined workflow, AI assistance is ad hoc and produces inconsistent output quality. AIEE's role is to standardise the workflow so teams get reliable, reviewable results.

### The PO Workspace

A local workspace environment (managed by Claude Code) that gives product owners access to AI-assisted spec writing, user story generation, and stakeholder review workflows. The PO workspace is seeded with product knowledge files from this repository.

**Why it matters:** POs are not engineers. The workspace abstracts away tooling complexity so they can focus on product thinking.

### Plugin System (EH Claude Code Plugin)

A plugin layer on top of Claude Code that adds Employment Hero-specific skills, agents, hooks, and commands. The plugin is the delivery mechanism for AIEE's workflows — it ships to all engineers via their Claude Code setup.

**Why it matters:** The plugin separates EH-specific behaviour from the base Claude Code tool, making it easier to version, test, and roll back changes.

### Progressive Disclosure (Knowledge Architecture)

A design principle applied to how product knowledge is structured and loaded into AI context. Knowledge is organised in layers — master index → family index → topic files — so the agent loads only what is relevant to the current task.

**Why it matters:** Context window is finite. Loading irrelevant knowledge degrades output quality. Progressive disclosure keeps the agent focused.

## Domain Boundaries

| In Scope | Out of Scope |
|----------|-------------|
| Claude Code plugin (skills, agents, hooks, commands) | Core Claude Code product (owned by Anthropic) |
| PO workspace and knowledge store | Feature specs and user stories (owned by each product family's PO) |
| AI workflow standards and guidelines | Engineering infrastructure (CI/CD, cloud, databases) |
| Internal developer experience tooling | Customer-facing AI features (Hero AI, SmartMatch — owned by respective families) |
