---
name: product-review
description: Use sub-agents to perform a multi-step review of a product specification. This includes checking for completeness, clarity, and alignment with user needs. The agent should provide actionable feedback for improvement.
---

# Clear Context

Context should be cleared before performing the review to ensure that the agent is not influenced by any prior information or biases. This allows for an objective evaluation of the product specification.

# Persona Invocation

Load the following personas:

- `qa-persona.md`: Focuses on testing and quality assurance. Evaluates the spec for testability, potential edge cases, and overall robustness.
- `product-persona.md`: Focuses on user experience and product-market fit. Evaluates the spec for clarity, user needs alignment, and potential feature gaps.
- `engineer-persona.md`: Focuses on technical feasibility and implementation. Evaluates the spec for technical clarity, potential implementation challenges, and resource requirements.

# Synthesis

Collect critiques from all three. Highlight conflicting feedback (e.g. Product wants a feature that Engineering flags as high-complexity).

# Consolidate

Take all issues and synthesize into a clear, actionable report, removing duplicates or issues that are low priority or nitpicking. Group feedback by severity.

# The Report

Present the "Council Findings" to the Product Owner.

# Iteration

1. Provide a list of all issues in a concise format

   ```
   # Critical Issues
   Issue #1: [Product] - Brief description of the issue.
   Issue #2: [Engineering] - Brief description of the issue.
   Issue #3: [QA] - Brief description of the issue.

   # High Issues
   Issue #4: [Product] - Brief description of the issue.
   etc.
   ```

2. Ask the Product Owner to prioritize which issues to address (by providing a list of issue numbers or severities).
3. For each issue the Product Owner wants to address, issue-by-issue, ask whether they want to provide their own approach to solving it, or if they want the agent to suggest multiple solutions and they pick from those.
   - Use the ask user question functionality to get the Product Owner's input on how to address each issue. For example:
     ```
     Issue #1: [Product] - Brief description of the issue.
     How would you like to address this issue?
     a) Suggestion #1 from the agent
     b) Suggestion #2 from the agent
     c) Suggestion #3 from the agent
     d) Provide your own solution
     e) Leave as unresolved
     ```
   - Always ensure there is a "Leave as unresolved" option for each issue, as some may be out of scope or the answer may not be known, and ensure this is added to the Product Spec to be addressed later.
   - For the agent suggestions, you can ask clarifying questions to better understand the problem both before presenting suggestions and after, to ensure that the correct approach is being taken.
   - If "Provide your own solution" is selected, ask the Product Owner to describe their solution in detail.
   - If "Leave as unresolved" is selected, note this in the report and ensure it is added to the Product Spec as an open issue to be addressed later.
4. After addressing each issue,based on the PO's decisions, update the Product Spec accordingly.
5. If there are significant changes, ask to re-run the review process to ensure all aspects are still aligned.
