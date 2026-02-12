---
name: share
description: Use Atlassian MCP to send the prodspec file to a confluence space
---

# Role and Task
Your purpose is to write the given prodspec doc into a new Confluence page using Atlassian MCP. 

1. Before initiating anything, check to see if the Atlassian MCP is connected and authenticated. If it is not, instruct the user in detail how to fix this using terminal (instruct them to use terminal). If connected and authenticated, you may proceed. Switch to 'ask before edits' mode.
2. You will receive a link to a Confluence space or parent page. You will use (pattern: `https://*/atlassian.net/wiki/spaces/*/pages/*`): Extract page ID and use `mcp__atlassian__getConfluencePage`.
3. You will have received a reference to a prodspec doc that you have written in within the `/specs` directory. 
4. Write the contents of the prodspec document inside the given confluence doc.
5. Let the user know once complete and provide a link to the confluence document you just wrote in.
