---
family: aiee
last-updated: 2026-03-31
tags: [aiee, features, plugin, skills, agents, workflows]
---

# AIEE — Features

## Feature Map

| Feature | Who Uses It | Status | Notes |
|---------|-------------|--------|-------|
| EH Claude Code Plugin | All engineers | Live | Delivered via Claude Code plugin system |
| `/eh:commit` skill | Engineers | Live | Auto-generates conventional commit messages |
| `/eh:pr` skill | Engineers | Live | Creates PRs with EH template and session tracking |
| `/eh:review` skill | Engineers | Live | Parallel code quality and security review |
| `/eh:build` skill | Engineers | Live | TDD-first implementation workflow |
| `/eh:autopilot` skill | Engineers | Live | Autonomous dev workflow — gather → build → commit → PR |
| PO Workspace | POs / PMs | Live | Local workspace for AI-assisted spec writing |
| `/prod-plan` skill | POs / PMs | Live | Generates technical spec from product feedback |
| `/prod-spec` skill | POs / PMs | Live | Generates user stories and acceptance criteria |
| `/prod-publish` skill | POs / PMs | Live | Publishes stories to Confluence |
| `/prod-review` skill | POs / PMs | Live | Pulls stakeholder feedback from Confluence |
| `/prod-update` skill | POs / PMs | Live | Applies feedback back to specs and Confluence |
| Product Knowledge Store | POs / PMs | Live | This repository — injected into PO workspace |
| `eh:workspace` agent | Engineers | Live | Manages multi-repo workspace lifecycle |
| `eh:code-reviewer` agent | Engineers | Live | Code quality and maintainability review |
| `eh:security-reviewer` agent | Engineers | Live | Security vulnerability detection |
| `eh:business-validator` agent | Engineers | Live | Validates implementation against PRD/ACs |
| Serena MCP integration | Engineers | Live | Semantic code navigation and symbol search |
| Atlassian MCP integration | Engineers / POs | Live | Jira and Confluence read/write via Claude |

## Known Gaps

- No analytics on skill/agent usage — cannot measure adoption or identify underused features.
- Knowledge store has no automated staleness detection — files can drift out of date silently.
- PO workspace setup (`/prod-setup`) requires manual repo cloning — not automated on first run.
- No self-serve way for a PO to add a new product family to the knowledge store without engineering help.
