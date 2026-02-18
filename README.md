# Product Requirements Assistant

> Turn product ideas into detailed specifications using Claude Code

## What is this?

Your personal product assistant that helps you:

- Interview yourself to uncover missing details
- Review requirements from multiple perspectives (users, developers, business)
- Generate technical specs and user stories
- Publish specs to Confluence for stakeholder review

## Quick Start

1. Open Claude Code in this project folder
2. Run `/prod-setup` to clone the code repositories (one-time setup)
3. Run `/prod-new my-feature` to create a feature workspace
4. Start speccing in the new workspace

That's it! Claude already knows about Employment Hero's products and terminology.

## Setup

### `/prod-setup` - Clone Repositories

Clones the team's code repositories into a shared `.repositories/` folder. Claude reads these when generating specs to understand existing patterns and architecture.

Run this once, and again whenever you want to pull the latest code.

### `/prod-new` - Create Feature Workspace

Creates an isolated workspace folder for a specific feature. Each workspace gets its own specs folder and product context files.

```
/prod-new shift-clocking
```

This opens a new VS Code window where you can start speccing.

## Commands

Use these inside a feature workspace:

### `/prod-problem` - Refine Your Problem

Helps you turn a vague idea into a clear problem statement. Good starting point when you're not sure how to frame the feature.

### `/prod-plan` - Create Technical Spec

Generates a detailed technical specification. Claude interviews you with product-friendly questions, then drafts the spec using patterns from the actual codebase.

```
/prod-plan

I want managers to approve timesheets in bulk
```

### `/prod-spec` - Create User Stories

Generates user stories and acceptance criteria in simple, non-technical language. Can work from a tech spec or directly from your description.

```
/prod-spec specs/claudeplan-timesheet-approval-2026-02-18.md
```

### `/prod-publish` - Publish to Confluence

Publishes your user stories to a Confluence page for stakeholder review.

### `/prod-review` - Collect Feedback

Pulls stakeholder comments from a Confluence page into a structured file for you to review and respond to.

### `/prod-update` - Apply Feedback

Applies your responses to feedback back into the specs and syncs with Confluence.

## Best Practices

**One feature = One workspace** - Use `/prod-new` for each feature to keep specs isolated.

**Start with `/prod-problem`** - If your idea is vague, refine the problem statement first.

**Use `/clear` between tasks** - Start fresh sessions within a workspace to keep conversations focused.

---

**Remember:** Quality output requires quality input. The more context you provide, the better your specs will be.

Think of Claude as your product thinking partner, not just a documentation tool.
