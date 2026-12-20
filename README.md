# Coastline Retail Group — Data Cloud Simulation

> **This is a simulation, not client work.** Coastline Retail Group Pty Ltd is a fictional company.
> This repository documents a self-directed Salesforce project built to develop
> and evidence implementation skills. No real customer data appears anywhere in it.

**Certification track:** Data Cloud Consultant
**Salesforce org:** Developer Edition (CLI alias `coastline`)
**Lab:** working copy maintained on `salesforce-dev` (Ubuntu 24.04 LTS, VirtualBox VM on my own hardware). `salesforce-dev` is my role name for the Ubuntu lab.
**Scope:** 10 weeks | source ingestion, data modelling, identity resolution, calculated insights, segmentation, activation, consent and privacy, governance handover

## The brief

Ten weeks as the incoming data specialist at a 62-store NSW and Victorian
homewares retailer whose customers exist three times over — once in the point of
sale, once in the e-commerce platform, once in the loyalty app — and where nobody
can answer how many customers the business actually has.

## What's in here

| Folder | Contents |
|---|---|
| `force-app/` | Salesforce metadata, when committed; currently a placeholder where no configuration files are present. |
| `seed/` | Apex scripts that build the starting data, including its deliberate defects |
| `deliverables/` | The written work: design docs, SOPs, analyses, runbooks |
| `evidence/` | Before/after screenshots and test results per phase |

`deliverables/` contains the written project work. The `force-app/` placeholder
does not evidence implemented configuration; review dated deliverables and
verification records for the work actually completed.

## Progress

Build log lives in `deliverables/build-log.md` — every change with its date,
reason, and the requirement it traces to.

## Setup update - 6 December 2026

Hemayet started automated Data Cloud provisioning. The latest supplied screenshot shows instance creation complete and metadata setup running. Overall completion and organisation locale remain unverified. See the [dated setup evidence](evidence/2026-12-06/data-cloud-setup-progress/README.md). The prerequisite notes below record the earlier baseline.

## Setup update - 7 December 2026

Data Cloud Setup now reports the instance live and connected. The default data space is Active and accessible; All Data Streams lists 17 items with New available. Account_Home remains Inactive with Last Run Status None. Ingestion, refresh history and organisation locale remain unverified. See the [dated recheck evidence](evidence/2026-12-07/data-cloud-provisioning-recheck/README.md).

## Org prerequisites

Unlike the other tracks, this one needs provisioning before any build can start:

- [x] **Provision Data Cloud.** Verified by the 7 December Setup UI: instance live and connected; default data space Active. This closes the provisioning prerequisite, not ingestion or functional acceptance.
- [ ] **Fix the org locale.** The org provisioned as `Country: United States`,
      `LanguageLocaleKey: en_US`. Every other org in this program is Australian.
      Set Locale to English (Australia), Currency to AUD, Time Zone to
      Australia/Sydney — **before** ingesting anything, because currency and date
      formats propagate into the data model and are painful to unpick afterwards.

---

Built by [Hemayet Hossain](https://github.com/hossainconsulting) · Sydney, Australia
Portfolio: [portfolio.hossainconsulting.com](https://portfolio.hossainconsulting.com)

## Verified Salesforce credentials

Hemayet Hossain holds four credentials verified through Salesforce's public credential record: Salesforce Certified Agentforce Specialist, Salesforce Certified Platform Administrator II, Salesforce Certified Platform App Builder, and Salesforce Certified Platform Administrator.

[View the public Salesforce credential record](https://trailhead.salesforce.com/en/credentials/certification-detail-print/?searchString=/EMytG9drkgo/H4/0tgVITa/sw2U8vhbkvkc3jqlaJgauY5cCr+PvNo4YAw1Ki9f) · [Review the Salesforce User Lifecycle SOP](https://github.com/hossainconsulting/salesforce-user-lifecycle-sop)


## AI contributor credit

**OpenAI Codex** is credited as an AI-assisted contributor (Chief of Engineer) for authorised
repository work under Hemayet Hossain's direction. This includes assistance
with documentation and repository maintenance; implementation or validation
contributions are recorded in the relevant commits and task evidence.

**Anthropic Claude Code** is also credited as an AI-assisted contributor (Chief of Staff) for
authorised repository work under Hemayet Hossain's direction, including coding,
writing and documentation. Commits it co-authored carry a
`Co-Authored-By: Claude` trailer.

**Grok Bot** is also credited as an AI-assisted contributor (Chief of Operations) for authorised
repository work under Hemayet Hossain's direction, including day-to-day operations,
schedules, outreach, site checks and reporting.

**Google Antigravity** is also credited as an AI-assisted contributor (Chief of Platform & Integration) for authorised repository work under Hemayet Hossain's direction, including cross-VM and MCP integrations, cloud platform orchestration, browser verification, and project-based Architect skills development.

Hemayet Hossain remains the project owner and decision-maker. These credits do
not represent separate GitHub accounts or collaborator invitations, and do
not change existing authorship, licensing or project completion claims.

---

## Connect

Built by **Hemayet Hossain**, Sydney, Australia. The portfolio links self-directed projects, dated evidence and credential records. Project status is documented separately from planned scope.

[Portfolio](https://portfolio.hossainconsulting.com/?utm_source=github&utm_medium=readme&utm_campaign=coastline-retail-group) ·
[All links](https://portfolio.hossainconsulting.com/links) ·
[GitHub](https://github.com/hossainconsulting) ·
[LinkedIn](https://www.linkedin.com/company/hossain-consulting) ·
[Instagram](https://www.instagram.com/hossainconsulting/) ·
[Reddit (agency)](https://www.reddit.com/user/hossainconsulting/) ·
[Reddit (personal)](https://www.reddit.com/user/hemayetAI/)
