# Coastline Data Cloud setup progress

Date: 6 December 2026, Australia/Sydney.
Target: fictional Coastline Retail Group Salesforce Developer Edition, alias `coastline`.
Source baseline: `875400a87ce95da71d0da8cdaf213f513087bb36`.
Requirement: preserve the setup progress and provisioning evidence supplied by Hemayet in chat.

## Evidence source and method

Codex visually reviewed Hemayet's screenshots from the guided session. These are observations from supplied screenshots, not direct API tests or a fresh browser inspection by Codex. Hemayet performed the Salesforce actions. No command exit status is available for UI actions.

The earlier terminal screenshot shows this identity query and one returned row:

```sh
sf data query --target-org coastline --query "SELECT Name, OrganizationType FROM Organization"
```

Observed output: `Coastline Retail Group` and `Developer Edition`. No fresh CLI query was run by Codex for this documentation task.

## Observed progression

1. The Data Cloud app opened. All Data Streams showed zero items and no visible New action. This alone did not prove a licence or provisioning failure.
2. The user detail page showed the System Administrator profile, Data Cloud Architect permission set assignment and Data Cloud permission set licence assignment.
3. Data Cloud Architect object settings for Data Streams showed Read, Create, Edit, Delete, View All Records and Modify All Records enabled. View All Fields was unchecked. No permissions were changed during these checks.
4. Open Data Spaces Setup returned a page-not-found-or-insufficient-permission message. Quick Find returned no Data Spaces entry in either Data Cloud Setup or full Setup. The underlying cause was not independently established.
5. Full Setup > Data Cloud Setup Home exposed Set Up Your Data Cloud Instance with a Get Started button and the automated provisioning checklist.
6. After Hemayet used Get Started, the latest screenshot showed a green check for Creating your Data Cloud instance and an active blue indicator for Setting up your metadata.
7. Initializing the Customer 360 Data Model, Making sure everything is ready to go, SSOT package installation and Syncing metadata for standard and custom objects to Data Cloud had no completion indicators in that screenshot.

## Result and limitations

Provisioning was started and instance creation completed according to the UI. Overall provisioning completion is NOT verified. Data Spaces availability after provisioning, stream creation, ingestion, modelling, identity resolution, segmentation and activation have not been verified or performed in this session.

The historical August org-locale finding remains open pending a fresh organisation-level check. The user detail screenshot showed English (Australia) and Australia/Sydney for that user, which does not establish the organisation's locale, currency or time zone. No ingestion should be represented as ready on this evidence.

Raw screenshots remain outside the repository because they include user identifiers and account information. This sanitised transcription omits usernames, email addresses, user IDs and org IDs. No credentials, auth caches or customer records are included. Supporting evidence is this record and the dated build-log entry; no screenshot export or Salesforce metadata export is claimed.

Hemayet confirmed Claude was idle and authorised this isolated documentation work in chat. Existing Claude branches and PRs were not changed.

## Repository validation

Documentation reviewed against the supplied screenshots and repository history. `git diff --check` passed before commit. Only this evidence record, the build log and a dated README progress note are included. No Salesforce tests were run because this change documents observations rather than implementing configuration.

## Next guided step

Wait for the automated setup status to update and inspect the result. Record completion or any error before returning to Data Spaces and Data Streams. Verify organisation locale, currency and time zone before ingestion. No completed implementation or acceptance test is claimed.
