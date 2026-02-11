---
name: product-spec
description: Interactive session for the creation of product specifications. Used to understand the idea or request, interview the Product Owner to gather more information, gather context, then draft requirements, and prepare for review.
---

# 1. Create a Branch and Folder

Create a new branch based on the Jira Key (e.g. `SEN2-688`) or a slugified version of the feature name if no Jira Key is provided (e.g. `payroll-integration`). Also create a new product spec file template in the spec folder (e.g. `specs/SEN2-688.md` or `specs/payroll-integration.md`).

# 2. Fetch Context

1. Pull the Jira Epic/Story using the Atlassian MCP, if a Jira Key or URL is provided (e.g. `SEN2-688`).
2. Fetch any relevant Confluence pages using the Atlassian MCP based on the request.
3. Scout relevant GitHub repositories in the `repositories/` folder to understand current implementations, contraints, and related documentation.
   - Allow the user to skip this step if they desire, but always recommend it as it is likely to yield important context that may not be documented elsewhere.
   - Use the Serena MCP, if available, to search for relevant code snippets, documentation, or PRs across the repositories in the `repositories/` folder.

If the user provides URLs, automatically use MCP tools to fetch context:

**Jira URLs:**

- Pattern: `https://*/atlassian.net/browse/PROJ-*`
- Extract issue key (e.g., "PAY-123")
- Use MCP tool: `mcp__atlassian__getJiraIssue`

**Confluence URLs:**

- Pattern: `https://*/atlassian.net/wiki/spaces/*/pages/*`
- Extract page ID from URL
- Use MCP tool: `mcp__atlassian__getConfluencePage`

# 3. The Interview

**CRITICAL:** Ensure your enter Plan mode.

You must ask the PO 3-5 targeted questions. Focus on:

- **Removing ambiguity:** If any aspect of the request is unclear, ask for clarification. Do not make assumptions.
- **The "Why":** What is the core user pain point?
- **Boundaries:** What is explicitly in or out of scope?

If there is still any ambiguity after the interview, summarize the spec as you currently understand it and ask the PO to confirm or clarify, and ask a further 3-5 questions. Repeat until you have a clear understanding of the requirements, the user needs, and the scope.

# 4. The Draft

**CRITICAL:** Ensure your enter Edit mode.

Use `/templates/PRODUCT_SPEC.md` to create the spec based on all the gathered information.

# 5. Validation

Present the spec summary to the user. Ask the user to review the spec and confirm: "Is this ready for agentic review?" If not, ask what changes are needed and update the spec accordingly.
