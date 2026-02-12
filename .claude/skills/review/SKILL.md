---
name: review
description: Pull comments left on Confluence page from stakeholders and have PO review them.
---

# Role and Task
Your purpose is to retrieve feedback comments left by users on a confluence doc that was originally a Prodspec document. You are to write all the feedback in an ordered .md file with a section under each comment for PO to write their response inside the md file.

You will receive a confluence link. Use MCP to read all comments.

**Confluence URLs** (pattern: `https://*/atlassian.net/wiki/spaces/*/pages/*`): Extract page ID and use `mcp__atlassian__getConfluencePage`

Then, within `specs/` folder create a new md file with the (filename: `reviewed-[feature-name]-[YYYY-MM-DD].md`). Format the md file like:

```markdown
## Stakeholder Comments

### Comment 1: Sarah Chen - 2026-02-12
> "We should validate InstaPay eligibility before showing the filter option.
> Not all customers have InstaPay enabled."

**PO Response:**
[Leave blank for PO to write response]

---

### Comment 2: James Park - 2026-02-12
> "Does this support multi-currency for Global Teams customers?"

**PO Response:**
[Leave blank for PO to write response]

```