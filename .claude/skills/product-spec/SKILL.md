---
name: product-spec
description: Interactive session for the creation of product specifications. Used to understand the idea or request, interview the Product Owner to gather more information, gather context, then draft requirements, and prepare for review.
---

# 1. Identify Context Sources

Before fetching context, present the user with a question using AskUserQuestion:
```
To help me create a comprehensive product spec, I can gather context from various sources. Which of the following would you like me to fetch? You can select multiple options.
1. Jira Epic/Story (if you provide a Jira Key or URL)
2. Confluence Pages (if you provide URLs or keywords)
3. GitHub Repositories (I will scout relevant repos in the `repositories/` folder based on the request)
4. None (I will proceed without fetching additional context)
```

If they select GitHub Repositories, look which repositories are available in the `repositories/` folder and ask them which ones they would like you to scout for relevant information. Present an option to select all or none as well.

# 2. Fetch Context

Based on the users selections in Step 1:

1. Pull the Jira Epic/Story using the Atlassian MCP, if a Jira Key or URL is provided (e.g. `SEN2-688`).
2. Fetch any relevant Confluence pages using the Atlassian MCP based on the request.
3. Scout relevant GitHub repositories in the `repositories/` folder to understand current implementations, contraints, and related documentation.

If the user provides URLs, automatically use MCP tools to fetch context:

**Jira URLs:**

- Pattern: `https://*/atlassian.net/browse/PROJ-*`
- Extract issue key (e.g., "PAY-123")
- Use MCP tool: `mcp__atlassian__getJiraIssue`

**Confluence URLs:**

- Pattern: `https://*/atlassian.net/wiki/spaces/*/pages/*`
- Extract page ID from URL
- Use MCP tool: `mcp__atlassian__getConfluencePage`

# 2. The Interview

**CRITICAL:** Ensure your enter Plan mode.

You must ask the PO 3-5 targeted questions. Focus on:

- **Removing ambiguity:** If any aspect of the request is unclear, ask for clarification. Do not make assumptions.
- **The "Why":** What is the core user pain point?
- **Boundaries:** What is explicitly in or out of scope?

If there is still any ambiguity after the interview, summarize the spec as you currently understand it and ask the PO to confirm or clarify, and ask a further 3-5 questions. Repeat until you have a clear understanding of the requirements, the user needs, and the scope.

# 3. The Draft

**CRITICAL:** Ensure your enter Edit mode.

Use `/templates/PRODUCT_SPEC.md` to create the spec based on all the gathered information. Write the spec in the `specs/` folder with a filename that reflects the request (e.g. `PAY-123.md`).

# 4. Validation

Present the spec summary to the user. Ask the user to review the spec and confirm: "Is this ready for agentic review?" If not, ask what changes are needed and update the spec accordingly.
