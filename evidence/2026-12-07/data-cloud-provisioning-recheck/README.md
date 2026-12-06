# Coastline Data Cloud provisioning and stream recheck

Date: 7 December 2026, Australia/Sydney.
Target: Coastline Retail Group Developer Edition, CLI alias `coastline`, fictional self-directed simulation.
Repository starting commit: `3cd5a25b8a62a098f8880fe9800f9bd6189d6db2`.

## Scope and sources

Hemayet requested saving today's findings, committing/pushing and a draft PR. Sources are his screenshots in this chat from the same previously identity-verified Coastline browser host. Codex reviewed those images; no new API identity query, metadata export or direct live browser inspection was performed for this recheck. The user navigated Setup and the app; no activation, stream creation, mapping changes or ingestion were requested or observed.

This updates the [6 December progress record](../../2026-12-06/data-cloud-setup-progress/README.md), which correctly left overall provisioning unverified. Historical evidence is preserved. Hemayet's earlier confirmation that Claude was idle applies to this continuing isolated documentation session; this is not live activity monitoring.

## Observed progress

- Data Cloud Setup Home now states: "Your Data Cloud instance is live and connected to your home org." Home Org Details reports 1 data space and 2 connections. This verifies the UI's provisioned-instance status; individual checklist steps and connection health were not separately tested.
- Data Spaces opens successfully, resolving the previously observed page access blocker for this user. Enhance Data Space Security shows Enabled. The only listed space is `default`; its details show Active, API name `default`, with blank prefix. No space was created or edited.
- The Data Cloud app opens. All Data Streams now reports 17 items and displays New, Delete Data Stream, Activate and Update Status actions. The earlier missing-New observation no longer applies to this session.
- Visible rows include Account_Home, BusinessHours_Home, Campaign_Home, Contact_Home, DataCategory_Home, DataCategoryGroup_Home, EngagementChannelType_Home, EventRelation_Home, ListEmail_Home, ManagedContent_Home, MarketSegment_Home, OpportunityContactRole_Home, Period_Home, Pricebook2_Home, PricebookEntry_Home and ProductCategory_Home. Visible rows show Salesforce CRM, Ingest, Inactive and Last Run Status None. The seventeenth name was below the screenshot boundary; no claim is made about its detail/status.

## Account_Home inspection

| Property | Observed value |
| --- | --- |
| Stream type/status | Ingest / Inactive |
| Last run status | None |
| Last refreshed, last processed records, total records | Blank, not a verified zero count |
| Created by/date | Automated Process; UI displays 7/12/2026, 12:04 am |
| Object category | Profile |
| Data lake object name/API name | Account_Home / Account_Home__dll |
| Field list count | 71 |
| Mapping panel | default data space; 33/76 fields mapped; READY |
| Frequency | Batch |
| Refresh mode | Upsert |
| Full refresh interval | None |
| Refresh day/month/week/hours | Blank |
| Automatic refresh delivery hour | Unchecked |
| Definition data source | Salesforce_Home |
| Definition creation type | Standard |
| Data platform data set item | SFDC |
| Connector type | Salesforce CRM |
| Data extract method | Full Refresh |
| Data extract field, bundle, file wildcard | Blank |
| Missing file is a failure; limited to new files; headerless retrieval | Unchecked |

Fields visible include Data Source, Data Source Object, Account Number, Account Source, Active, Annual Revenue and Billing City. The difference between the field-list count (71) and mapping denominator (76) was not investigated. READY is the displayed mapping state, not proof of correct mappings or successful ingestion. Automated Process attribution is observed for Account_Home only; the creation mechanism for all streams was not established.

Refresh History was requested, but the subsequent screenshot still had Fields selected. Refresh History contents remain UNVERIFIED. Last Run Status None and blank counters do not constitute a successful ingestion test.

## Changes and actual validation

Documentation only: this sanitized record, dated README status/prerequisite correction and build-log entry. Raw screenshots are excluded because org/user/record IDs and tenant endpoints are unnecessary in repository evidence. No credentials, auth artifacts or customer records are included.

Procedure: manually cross-check transcription against screenshots, inspect the task-only staged diff for privacy/secrets and run `git diff --cached --check` before commit. Result: passed (exit 0). Verify pushed SHA and GitHub evidence path after upload; report commit and draft PR in chat. No software or Salesforce functional tests run for this documentation change.

## Remaining limits and next step

Organization-level locale, currency and timezone remain unrechecked; a user's Australian preferences do not close the historical US-org-locale finding. No new source connection, stream activation, data extraction, mapping acceptance, identity resolution, insight, segmentation or activation test is claimed. No credits/usage or all-streams health audit performed.

Next small read-only step: actually select Refresh History and inspect its contents. Before ingestion, recheck organization locale/currency/timezone and agree the synthetic source and mapping scope with Hemayet. Provisioned infrastructure is not completion of the 10-week business simulation.
