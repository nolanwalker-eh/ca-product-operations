---
name: product-finalise
description: Uploads the final product spec to Jira and creates Jira tickets for the development team, and updates the GitHub repository with the final spec and ticket links.
---

# Decomposition

Break the Spec into discrete Jira Stories (Single Problem ownership)

# Sync

Use Atlassian MCP to create/update Jira tickets and attach the final Markdown Spec, ask the user to review and sign off each ticket before it is created/updated before moving on to the next one.

# Update GitHub

Commit the changes and raise a PR to the main branch with the final spec and Jira ticket links in the description.
