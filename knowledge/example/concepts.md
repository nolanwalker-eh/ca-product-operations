---
family: example
last-updated: 2026-03-31
tags: [example, concepts, template]
---

# Example: Concepts

> **Purpose of this file:** Define the domain's core concepts — the mental models and vocabulary that everyone (product, engineering, design) must share. This is the "what is it?" file, not the "how does it work?" file.

---

## What Is [This Domain]?

Start with a one-paragraph plain-English description of what this product area is and who it serves.

**Example:**
> Leave Management is the system through which employees request time off and managers approve or decline those requests. It connects to payroll to ensure leave balances are deducted correctly and reflects in the employee's payslip.

---

## Key Concepts

List the two to five concepts that are *unique* to this domain and that someone unfamiliar with it would need to understand before doing any meaningful work.

### Concept 1: [Name]

**Definition:** One to two sentences explaining what this concept is.

**Why it matters:** One sentence on why this concept exists or why it is non-obvious.

**Example:**
> **Leave Balance** — The number of days (or hours) an employee is entitled to take as leave, calculated based on their accrual rate, employment type, and any leave already taken.
> Why it matters: Balances must stay in sync between HR and payroll — a discrepancy causes payslip errors that are very difficult to unwind.

### Concept 2: [Name]

*(Repeat pattern)*

---

## Domain Boundaries

What does this domain own, and what does it deliberately *not* own?

| In Scope | Out of Scope |
|----------|-------------|
| Leave requests and approvals | Payroll processing (owned by Payroll family) |
| Balance accrual rules | Time tracking (owned by Time & Attendance family) |

This section prevents scope creep and clarifies handoffs in specs.
