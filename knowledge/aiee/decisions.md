---
family: aiee
last-updated: 2026-03-31
tags: [aiee, decisions, rationale, architecture]
---

# AIEE — Decisions

## Decision Log

---

### 2026-03 Knowledge files live in a dedicated repo, not inside each squad's codebase

**Status:** Accepted

**Decision:**
Product knowledge files are stored in a standalone `product` repository, not colocated with the engineering codebases they describe.

**Context:**
Early prototypes embedded knowledge files inside `.claude/knowledge/` in each engineering repo. POs needed access to these files but rarely had direct access to engineering repositories. Keeping knowledge inside engineering repos also meant updates required an engineering PR, creating unnecessary friction for PO-owned content.

**Alternatives Considered:**

| Option | Why Rejected |
|--------|-------------|
| Knowledge in each engineering repo | Required POs to raise engineering PRs for content updates |
| Confluence-only knowledge | Not structured for efficient AI ingestion; free-text pages load too much irrelevant context |
| Single flat knowledge file | Becomes unwieldy as content grows; no way to load only relevant context |

**Rationale:**
A dedicated repo gives POs ownership and a clear contribution workflow, decouples knowledge updates from engineering release cycles, and allows the knowledge structure to be versioned and reviewed independently.

**Consequences:**
The PO workspace must clone or reference this repo at startup. Knowledge can drift out of sync with the engineering codebase if POs don't maintain it — this is a known trade-off accepted in favour of PO autonomy.

---

### 2026-03 Progressive disclosure pattern for knowledge architecture

**Status:** Accepted

**Decision:**
Knowledge files are organised in a three-level hierarchy (master index → family index → topic files) rather than a flat structure or a single large file.

**Context:**
AI agents have a finite context window. In early testing, loading all knowledge files for every task degraded output quality and wasted tokens on irrelevant content. A flat list of files with no index gave the agent no signal about which files to open.

**Alternatives Considered:**

| Option | Why Rejected |
|--------|-------------|
| Single large knowledge file | No surgical loading; irrelevant content always present |
| Flat folder of files | Agent had no way to assess relevance without opening each file |
| Embedding knowledge in prompts | Not maintainable by non-engineers; can't be versioned separately |

**Rationale:**
The three-level hierarchy mirrors how a human expert navigates a large knowledge base — scan the index, identify the relevant section, read only what is needed. Index files act as relevance signals, letting the agent skip entire families without opening them.

**Consequences:**
Index files (`KNOWLEDGE.md`, `_index.md`) must be kept up to date as new files are added, or the progressive disclosure breaks down. This is an ongoing maintenance responsibility for contributors.

---

### 2026-02 EH-specific behaviours delivered via Claude Code plugin, not forked tooling

**Status:** Accepted

**Decision:**
Employment Hero-specific AI workflows are delivered as a Claude Code plugin rather than a fork or custom wrapper around Claude Code.

**Context:**
The team evaluated building a standalone internal CLI, forking Claude Code, or using the plugin system. The plugin system was the newest option and least proven at the time of the decision.

**Alternatives Considered:**

| Option | Why Rejected |
|--------|-------------|
| Standalone internal CLI | High maintenance burden; would need to replicate all Claude Code capabilities |
| Fork of Claude Code | Diverges from upstream; security patches and new features require manual merging |
| Wrapper script | Limited extensibility; can't add new agents, hooks, or skills cleanly |

**Rationale:**
The plugin system allows EH to add skills, agents, hooks, and commands without touching Claude Code internals. Upstream improvements are inherited automatically. The maintenance surface is limited to EH-specific behaviour only.

**Consequences:**
EH is dependent on Anthropic maintaining a stable plugin API. Breaking changes to the plugin system require updates to the EH plugin. This risk is accepted given the significant reduction in maintenance overhead compared to alternatives.
