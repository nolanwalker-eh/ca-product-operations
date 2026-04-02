---
family: example
last-updated: 2026-03-31
tags: [example, decisions, rationale, template]
---

# Example: Decisions

> **Purpose of this file:** Capture *why* things are built the way they are. This is the highest-value file in a family — it prevents POs and engineers from re-litigating solved problems or repeating past mistakes.
>
> Each entry follows the format: **Decision → Context → Alternatives considered → Rationale → Consequences**.

---

## Decision Log

---

### [YEAR-MONTH] Decision Title

**Status:** Accepted | Superseded | Deprecated

**Decision:**
One sentence stating what was decided.

> *Example: Leave requests are submitted against calendar days, not business days.*

**Context:**
Why did this decision need to be made? What was the situation or problem?

> *Example: Employees in different regions have different working weeks (5-day AU vs. compressed 4-day schedules). Using business days required knowing each employee's work pattern at submission time, which was not reliably stored in the system.*

**Alternatives Considered:**

| Option | Why Rejected |
|--------|-------------|
| Business-day calculation | Required work pattern data that wasn't reliably stored |
| Let employees choose | Created inconsistency in how leave balances were deducted |

**Rationale:**
Why was this option chosen over the others?

> *Calendar days provided a consistent, unambiguous unit that did not depend on downstream data quality.*

**Consequences:**
What trade-offs did this decision introduce? What must future work be aware of?

> *Consequence: Part-time employees appear to "use up" more leave than full-time employees for the same number of actual working days off. This is surfaced to employees in the UI with an explanatory tooltip. Any future work on part-time leave entitlements must account for this.*

---

### [YEAR-MONTH] Add Another Decision Here

*(Copy the template above)*

---

## How to Add a Decision

A decision belongs here if:
- It was **non-obvious** — a reasonable engineer or PO could have gone the other way.
- It **constrains future work** — someone making a related change needs to know about it.
- It answers a question that has been asked **more than once**.

Do not document decisions that are obvious from the code or that have no lasting consequences.
