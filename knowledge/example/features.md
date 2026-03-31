---
family: example
last-updated: 2026-03-31
tags: [example, features, capabilities, template]
---

# Example: Features

> **Purpose of this file:** Describe the current feature set — what users can do today. This is the "what exists?" file. It helps AI avoid re-inventing features and helps POs see gaps.

---

## Feature Map

List all major capabilities grouped by theme or user type. Use a table for scannability.

| Feature | Who Uses It | Status | Notes |
|---------|-------------|--------|-------|
| Submit leave request | Employee | Live | Mobile + web |
| Approve / decline leave | Manager | Live | Email notification triggers |
| Leave balance dashboard | Employee | Live | — |
| Bulk leave approval | Manager | In development | AIEE-123 |
| Leave calendar overlay | Manager | Planned | — |

**Status values:** `Live`, `In development`, `Planned`, `Deprecated`

---

## Feature Details

For features that are complex or non-obvious, add a short description beneath the table.

### Bulk Leave Approval

Managers can select multiple pending leave requests and approve or decline them in a single action. Designed for large teams with weekly leave cycles.

**Constraints:**
- Maximum 50 requests per bulk action.
- All selected requests must be from employees the manager directly manages.
- An audit log entry is created for each individual approval, not one entry for the bulk action.

---

## Known Gaps

Capture gaps that have been identified but not yet planned. This helps POs spot quick wins.

- No integration with public holiday calendars — managers must manually account for public holidays when reviewing requests.
- Leave reason is free text with no categorisation — cannot report on leave by type (e.g. sick vs. personal).
