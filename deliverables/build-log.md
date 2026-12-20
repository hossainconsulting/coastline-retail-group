# Build log — Coastline Retail Group Internship

Every change, with the reason and the requirement it traces to. This is the
artefact that survives the project and the one an auditor or a successor reads.

| Date | Component | Type | Change | Why / requirement |
|---|---|---|---|---|
| 19/08/2026 | Org: `coastline` | Provisioning | Developer Edition created, org named Coastline Retail Group (`00DgL00000b5uvVUAQ`), authenticated to the CLI as alias `coastline` | Dedicated org for the Data Cloud track. The four existing orgs are each allocated to a certification track; ingesting into any of them would pollute graded work |
| 19/08/2026 | Org: `coastline` | Audit | Data Cloud entitlements confirmed present (`Data Cloud` PSL Active, 200,000) but **not provisioned** — `DataspaceScope` does not resolve | Establishes the starting position. Provisioning is a prerequisite, not part of the build |
| 19/08/2026 | Org: `coastline` | Finding | Org provisioned with US locale (`Country: United States`, `LanguageLocaleKey: en_US`) against an Australian scenario | Must be corrected before ingestion — currency and date formats propagate into the data model. Instance `CAN98` is unrelated and not changeable |
| 06/12/2026 | Data Cloud setup | Progress evidence | Hemayet started automated provisioning. Supplied UI evidence shows instance creation complete and metadata setup running; overall completion unverified | Records the prerequisite work without claiming readiness. See [dated evidence](../evidence/2026-12-06/data-cloud-setup-progress/README.md). Historical org-locale finding still needs a fresh check before ingestion |
| 07/12/2026 | Data Cloud setup and Account_Home | Recheck evidence | Setup reports instance live/connected; default space Active and accessible; 17 streams listed and New available. Account_Home Inactive, no last run; mapping panel 33/76 READY | Closes earlier provisioning/access uncertainty without claiming ingestion. Refresh History and org locale still unverified. See [dated recheck](../evidence/2026-12-07/data-cloud-provisioning-recheck/README.md) |
| 20/12/2026 | Org: `coastline` | Verification | Locale English (Australia), currency AUD, time zone Australia/Sydney confirmed in Company Information and SOQL; 0 Accounts | Closes the 19/08/2026 locale finding before ingestion. See [evidence](../evidence/2026-12-20/org-locale-check/README.md) |
