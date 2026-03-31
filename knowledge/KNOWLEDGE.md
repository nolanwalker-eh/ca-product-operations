# Product Knowledge Index

This is the master index for all product knowledge at Employment Hero.
AI agents load this file first, then use family `_index.md` files to decide which topic files are relevant before opening them.

## How to Navigate

1. **Find the right family** — Each product domain has its own folder below.
2. **Read the family `_index.md`** — It describes what each file covers without opening them.
3. **Open only what's relevant** — Files are designed for surgical reads.

## Shared Knowledge (Cross-Family)

| File | Description |
|------|-------------|
| [shared/glossary.md](shared/glossary.md) | Company-wide terminology, abbreviations, and product-specific language |
| [shared/product-overview.md](shared/product-overview.md) | High-level overview of all Employment Hero product pillars |

## Product Families

| Family | Folder | Description |
|--------|--------|-------------|
| AIEE | `aiee/` | AI Engineering Enablement — Claude Code plugin, PO workspace, knowledge store |
| HR | `hr/` | Core HR, onboarding/offboarding, performance, engagement |
| Payroll | `payroll/` | Self-service payroll, KeyPay integration, regional compliance |
| Benefits | `benefits/` | Perks, EWA/InstaPay, EAP, marketplace |
| Autopay | `autopay/` | Managed payroll platform, SAP partner hub, pay cases |
| Global Teams | `global-teams/` | EOR services, international hiring, cross-border payroll |
| Time & Attendance | `time-attendance/` | Timesheets, rostering, clock in/out, leave management |
| Recruitment | `recruitment/` | ATS, SmartMatch, hiring portal, offer management |
| Hero AI | `hero-ai/` | AI assistant, SmartMatch AI, content generation, AI onboarding |
| Platform | `platform/` | Integrations, API, automation, multi-tenancy |

## Example

See [example/](example/_index.md) for a fully worked example of how to structure a family folder.

---

> **For contributors:** See the [README](../README.md) for contribution guidelines.
