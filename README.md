# Product Requirements Assistant

> Turn product ideas into detailed specifications and Jira tickets using Claude Code

## What is this?

Your personal product assistant that helps you:
- Interview yourself to uncover missing details
- Review requirements from multiple perspectives (users, developers, business)
- Generate Confluence specs and Jira tickets automatically

## Quick Start

1. Open Claude Code in this project folder
2. Start chatting with Claude
3. Use the three workflow commands below

That's it! Claude already knows about Employment Hero's products and terminology.

## The Three Commands

### `/product-spec` - Create Your Spec

Starts an interview to define your requirements.

**Example:**
```
/product-spec

I want managers to approve timesheets in bulk
```

Claude asks clarifying questions, helps you think through edge cases, and drafts a complete spec.

### `/product-review` - Get Feedback

Reviews your spec from multiple perspectives:
- End user experience
- Technical feasibility
- Business value

Get actionable feedback before development starts.

### `/product-finalise` - Create Tickets

Uploads your spec to Confluence and creates development-ready Jira stories with proper linking.

## Best Practices

**One feature = One session** - Start fresh for each feature to keep conversations focused.

**Be specific about goals:**
- ❌ "Make timesheets better"
- ✅ "Reduce manager review time by 50%"

**Iterate:** Use `/product-review` to refine, then update your spec.

## Writing Good Requirements

**Do:**
- Focus on the problem, not the solution
- Include the "why" behind each feature
- Think about different user scenarios
- Define what success looks like

**Don't:**
- Assume technical details
- Skip edge cases
- Forget existing workflows

## Common Scenarios

**"I have a rough idea"** → Start with `/product-spec` and let Claude interview you.

**"I have a detailed spec"** → Use `/product-review` for feedback, then `/product-finalise`.

**"Is this technically possible?"** → Claude will flag concerns during `/product-spec` or `/product-review`.

**"Updating an existing feature?"** → Mention the feature name; Claude can search Jira/Confluence.

## Knowledge Base

Claude automatically references these files:
- [company-overview.md](knowledge/company-overview.md) - Who we are
- [product-overview.md](knowledge/product-overview.md) - Our products
- [glossary.md](knowledge/glossary.md) - EH-specific terms

## Effective Prompts

**Good:**
- "I need a feature that helps payroll admins identify missing timesheets before cutoff"
- "Review this focusing on the employee experience"
- "What am I missing in this requirement?"

**Less effective:**
- "Make it better"
- "Add some reports"
- "Fix this"

## Getting Help

- Ask questions naturally: "How does the review process work?"
- Request clarification: "Can you explain that in simpler terms?"
- Use `/help` for general Claude Code commands

## Why This Matters

**Traditional approach:** Write doc → Get comments → Update → Create tickets → Link everything

**With this assistant:** Have conversation → Get feedback → Generate everything automatically

**Result:** Less time documenting, more time strategizing.

---

**Remember:** Quality output requires quality input. The more context you provide, the better your specs will be.

Think of Claude as your product thinking partner, not just a documentation tool.
