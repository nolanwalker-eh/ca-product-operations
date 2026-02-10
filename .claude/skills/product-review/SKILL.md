---
name: product-review
description: Use sub-agents to perform a multi-step review of a product specification. This includes checking for completeness, clarity, and alignment with user needs. The agent should provide actionable feedback for improvement.
---

# Persona Invocation

Load the following personas:

- `qa-persona.md`: Focuses on testing and quality assurance. Evaluates the spec for testability, potential edge cases, and overall robustness.
- `product-persona.md`: Focuses on user experience and product-market fit. Evaluates the spec for clarity, user needs alignment, and potential feature gaps.
- `engineer-persona.md`: Focuses on technical feasibility and implementation. Evaluates the spec for technical clarity, potential implementation challenges, and resource requirements.

# Synthesis

Collect critiques from all three. Highlight conflicting feedback (e.g. Product wants a feature that Engineering flags as high-complexity).

# The Report

Present the "Council Findings" to the PO.

# Iteration

Ask: "Which changes should we apply?" and "Which changes should be ignored for now?"

Based on the PO's decisions, update the Product Spec accordingly. If there are significant changes, ask to re-run the review process to ensure all aspects are still aligned.
