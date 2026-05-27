# A.4.2 Resource documentation

*ISO/IEC 42001:2023 Annex A · A.4 Resources for AI systems · worked example in SimpleRisk Core · part of [the example set](../README.md)*

## Why this control

- **You cannot manage what you have not listed.** Each AI system depends on data, tools, computing, people and a supplier, and losing any one can stop it.
- **A small team cannot keep it all in memory.** If the Head of IT is away, someone else must be able to see what the library recommender runs on and who supports it.
- **Impact assessments and audits start here.** Both need an up-to-date record of what each system uses.

## The control

In plain words, A.4.2 asks the organisation to identify and record the resources each AI system needs across its life cycle and other AI-related activities. In SimpleRisk the control is entered under **Governance → Define Control Frameworks → Create Controls**.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Control Short Name | Resource documentation |
| Control Long Name | Each AI system has a resource record covering data, tools, computing, people and suppliers |
| Control Number | A.4.2 |
| Control Description | The AI system inventory has a resource record for each system listing its data sources, software and tools, computing and hosting, the people and skills it needs, the supplier and contract, and the life cycle stage. Owners update the record on any change and confirm it each term. |
| Supplemental Guidance | Add five resource columns to the existing inventory rather than starting a new document. For supplier systems, record what the school provides (data, accounts, devices) and what the supplier provides. For AI-05, record the code repository, libraries and the machine it trains on. |
| Control Class · Phase · Family · Priority | Administrative · Map · Resources for AI systems · Medium |
| Mapped Control Frameworks | ISO/IEC 42001:2023, mapped by Add Mapping |
| Mitigation Percent | 30 |

**AI systems this example touches:** [AI-01 Learner progress early-warning analytics](../ai-systems/README.md#ai-01), [AI-02 AI marking and feedback assistant](../ai-systems/README.md#ai-02), [AI-03 Website enquiry chatbot](../ai-systems/README.md#ai-03), [AI-04 Staff generative AI assistant](../ai-systems/README.md#ai-04), [AI-05 Library reading recommender](../ai-systems/README.md#ai-05), [AI-06 AI-writing indicator in the plagiarism checker](../ai-systems/README.md#ai-06)

**Related:** ISO/IEC 27001:2022 A.5.9 · NIST AI RMF MAP 2 · ISO/IEC 23894:2023 5.4.4 ([crosswalk](../docs/framework-crosswalk.md))

## The linked AI risk

Entered under **Risk Management → Submit Risk**, with Classic scoring.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Subject | Resources an AI system depends on are unknown until they fail |
| Category | AI operations |
| Site/Location | Main campus |
| Control Regulation · Control Number | ISO/IEC 42001:2023 · A.4.2 |
| Affected Assets | The AI system inventory, supplier contracts, the in-house recommender's code and data |
| Owner | Head of IT (the Owner's Manager is the deputy head (academic)) |
| Risk Source | Process |
| ISO/IEC 42001 Annex C reference | C.3.6 System life cycle issues |
| Risk Scoring Method | Classic |
| Current Likelihood | Medium: the inventory lists systems but not what each depends on |
| Current Impact | Medium: an unlisted dependency, such as a licence or a data feed, can stop a system mid-term with no plan to restore it |
| Risk Assessment | The inventory names each system, its owner and its supplier, but not the data feeds, licences, accounts or skills it relies on. When the student information system changed its export format, the early-warning analytics stopped updating for three weeks before anyone linked the two. |

SimpleRisk has no field for the Annex C reference. Put it in the risk's Additional Notes, or add it as a custom field if you have the Customization Extra.

## The mitigation plan

Planned on the risk's **Mitigation** tab, with A.4.2 attached in the Mitigation controls card so a failed test shows against this risk.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Planning Strategy | Mitigate |
| Planned Mitigation Date | End of the current term |
| Mitigation Effort | Minor |
| Mitigation Cost | Your lowest cost range (staff time) |
| Mitigation Owner · Team | Head of IT · system owners |
| Mitigation Percent | 30 |
| Current Solution | Inventory lists systems, owners and suppliers only. |
| Security Requirements | A resource record for every system in the inventory covering data, tools, computing, people and supplier; life cycle stage recorded; owner confirmation each term; updates within 10 school days of a change. |
| Security Recommendations | Record the renewal date of every supplier contract and licence in the resource record so lapses are seen in advance. |
| Mitigation controls | A.4.2 Resource documentation |

## The compliance test

Defined under **Compliance → Define Tests**, against the A.4.2 control.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Test Name | AI resource record check |
| Control Name | Resource documentation (A.4.2) |
| Tester · Additional Stakeholders | Bursar · a head of department |
| Schedule · Test Frequency | Interval · 365 days |
| Audit Lead-In Days | 30 |
| Objective | Show that every AI system has a complete, current resource record that matches reality. |
| Approximate Time | 2 hours |
| Tags | ai resources, inventory |

**Test Steps**

1. Open the AI system inventory and check that each system has all five resource fields completed.
2. Pick three systems and compare the recorded data sources and accounts with what the system's admin console or settings actually show.
3. Compare the supplier and licence details with the bursar's contract register, including renewal dates.
4. Check the owner confirmation dates for each system for the last three terms.
5. Open the change log for the year and confirm each change was reflected in the resource record within 10 school days.

**Expected Results** (the pass criteria)

- 100% of systems in the inventory have all five resource fields completed.
- The three systems sampled show no undocumented data source, account or tool.
- Supplier and renewal details match the contract register for every system.
- Owners confirmed their records in each of the last three terms.

Any missed criterion means **Fail**. A test that could not be run at all is **Inconclusive**.

**Evidence to upload on the audit**

- The inventory export with resource fields, dated within the audit window.
- Screenshots of the three sampled systems' settings.
- The contract register extract.
- Owner confirmation records.

If the result is Fail, link the audit to the risk above so the failure shows on the risk register.

## Review cadence

| What | How often | Who | Where |
| --- | --- | --- | --- |
| Resource record update | Within 10 school days of any change | System owner | Asset Management (AI system assets) and the inventory |
| Owner confirmation | Each term | System owners, prompted by the Head of IT | Outside SimpleRisk (inventory sign-off) |
| Resource check (the audit) | Every 365 days, raised 30 days ahead | Bursar, with a head of department | Compliance → Manage Audits (Active Audits) |
| Risk management review | As the risk's Next Review Date sets it, at least each term | Deputy head (academic) | Risk Management → Perform Reviews |

## Entering it in SimpleRisk

Follow the [eight steps in the README](../README.md#entering-an-example-in-simplerisk), using the tables above. For a portfolio, screenshot the control, the mitigation, the test and the first audit.
