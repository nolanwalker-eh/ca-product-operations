# Product Requirements Assistant

> Turn product ideas into detailed specifications using Claude Code

## What is this?

Your personal product assistant that helps you:
- Interview yourself to uncover missing details
- Review requirements from multiple perspectives (users, developers, business)

## Quick Start

1. Open Claude Code in this project folder
2. Start chatting with Claude
3. Use the workflow commands below

That's it! Claude already knows about Employment Hero's products and terminology.

## Adding Repositories

To provide Claude Code access to repositories:

1. Find the relevant GitHub repository on [github.com](https://github.com/)
2. Click the green "Code" button and in the drop down, copy the SSH URL (e.g. `git@github.com:Thinkei/frontend-core.git`)
3. Right-click the `repositories` folder and click `Open in Integrated Terminal`
4. Run `gh repo clone git@github.com:Thinkei/frontend-core.git`

Repeat this for each repository used by your team.

## Commands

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

## Best Practices

**One feature = One session** - Start fresh for each feature to keep conversations focused using `/clear` to start a new session.

**Iterate:** Use `/product-review` to refine, then update your spec.

---

**Remember:** Quality output requires quality input. The more context you provide, the better your specs will be.

Think of Claude as your product thinking partner, not just a documentation tool.
