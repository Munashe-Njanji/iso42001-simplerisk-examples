# A.4.5 System and computing resources

*ISO/IEC 42001:2023 Annex A · A.4 Resources for AI systems · worked example in SimpleRisk Core · part of [the example set](../README.md)*

## Why this control

- **Power and connectivity are not guaranteed.** Load-shedding and slow links can stop cloud AI tools during lessons or at report time.
- **The in-house model runs on school hardware.** The recommender trains on one ageing desktop with no backup of the trained model.
- **Where data is processed matters.** Each supplier system processes learner data on servers outside the school, often outside Zimbabwe, and the school must know where.

## The control

In plain words, A.4.5 asks the organisation to record the computing and system resources its AI systems use, such as hardware, hosting, network and where processing takes place. In SimpleRisk the control is entered under **Governance → Define Control Frameworks → Create Controls**.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Control Short Name | System and computing resources |
| Control Long Name | Computing, hosting and connectivity for each AI system are recorded and kept resilient |
| Control Number | A.4.5 |
| Control Description | Each AI system's resource record states where it runs (school hardware or supplier cloud), the hosting region, the network and power it depends on, its capacity limits and its backup and recovery arrangement. The Head of IT checks these each term and tests recovery of the in-house model. |
| Supplemental Guidance | For cloud systems, ask suppliers for the hosting region and record it. For AI-05, keep a copy of the trained model and data snapshot on the school's backup and note the restore steps. Note which systems are needed at peak times, such as report writing, and confirm the generator and backup link cover them. |
| Control Class · Phase · Family · Priority | Technical · Map · Resources for AI systems · Medium |
| Mapped Control Frameworks | ISO/IEC 42001:2023, mapped by Add Mapping |
| Mitigation Percent | 50 |

**AI systems this example touches:** [AI-01 Learner progress early-warning analytics](../ai-systems/README.md#ai-01), [AI-02 AI marking and feedback assistant](../ai-systems/README.md#ai-02), [AI-03 Website enquiry chatbot](../ai-systems/README.md#ai-03), [AI-04 Staff generative AI assistant](../ai-systems/README.md#ai-04), [AI-05 Library reading recommender](../ai-systems/README.md#ai-05), [AI-06 AI-writing indicator in the plagiarism checker](../ai-systems/README.md#ai-06)

**Related:** ISO/IEC 27001:2022 A.8.6; A.8.14 · NIST AI RMF MAP 2 · ISO/IEC 23894:2023 5.4.4 ([crosswalk](../docs/framework-crosswalk.md))

## The linked AI risk

Entered under **Risk Management → Submit Risk**, with Classic scoring.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Subject | AI systems fail at critical times because computing and connectivity limits are not planned for |
| Category | AI operations |
| Site/Location | Main campus |
| Control Regulation · Control Number | ISO/IEC 42001:2023 · A.4.5 |
| Affected Assets | The recommender's training machine and model, the school network and backup link, supplier cloud services |
| Owner | Head of IT (the Owner's Manager is the bursar) |
| Risk Source | System |
| ISO/IEC 42001 Annex C reference | C.3.5 System hardware issues |
| Risk Scoring Method | Classic |
| Current Likelihood | Medium: power cuts occur most weeks and the single internet link failed twice last term |
| Current Impact | Medium: losing the early-warning analytics or marking assistant at report time delays reports, and losing the recommender's only model copy means retraining from scratch |
| Risk Assessment | Supplier systems depend on one internet link with a slow backup. The recommender's trained model exists only on the desktop it was built on. Hosting regions for three supplier systems are unknown, so the school cannot tell parents where their children's data is processed. A breach at a host would still require notice to POTRAZ within 24 hours under SI 155 of 2024. |

SimpleRisk has no field for the Annex C reference. Put it in the risk's Additional Notes, or add it as a custom field if you have the Customization Extra.

## The mitigation plan

Planned on the risk's **Mitigation** tab, with A.4.5 attached in the Mitigation controls card so a failed test shows against this risk.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Planning Strategy | Mitigate |
| Planned Mitigation Date | End of the current term |
| Mitigation Effort | Considerable |
| Mitigation Cost | A middle cost range (backup link upgrade and storage) |
| Mitigation Owner · Team | Head of IT · bursar |
| Mitigation Percent | 50 |
| Current Solution | One internet link with a slow backup. Generator covers the server room only. Model not backed up. Hosting regions partly unknown. |
| Security Requirements | Hosting region recorded for every supplier system; a backup copy of the AI-05 model and data snapshot with a tested restore; generator and backup link coverage for the network core at report time; capacity limits recorded; termly check. |
| Security Recommendations | Schedule heavy AI tasks, such as retraining the recommender, outside school hours and away from known load-shedding slots. |
| Mitigation controls | A.4.5 System and computing resources |

## The compliance test

Defined under **Compliance → Define Tests**, against the A.4.5 control.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Test Name | AI computing and recovery check |
| Control Name | System and computing resources (A.4.5) |
| Tester · Additional Stakeholders | Head of IT · bursar |
| Schedule · Test Frequency | Interval · 90 days |
| Audit Lead-In Days | 14 |
| Objective | Show that computing and hosting are recorded for every AI system and that the in-house model can be restored. |
| Approximate Time | 3 hours |
| Tags | ai computing, resilience, backup |

**Test Steps**

1. Open each system's resource record and check the hosting location, region, power and network dependency fields are complete.
2. Restore the AI-05 trained model from backup onto a second machine and run a test recommendation.
3. Disconnect the main internet link for 15 minutes outside lesson time and confirm AI-01 and AI-04 are reachable on the backup link.
4. Check the generator log for the last 90 days and confirm the network core stayed powered during recorded power cuts.
5. Check that each supplier's hosting region confirmation is dated within 12 months.

**Expected Results** (the pass criteria)

- 100% of systems have hosting, region, power and network fields completed.
- The model restores and returns a recommendation within 2 hours.
- AI-01 and AI-04 stay reachable during the link test.
- The generator log shows the network core powered during every recorded cut.
- Every supplier hosting confirmation is under 12 months old.

Any missed criterion means **Fail**. A test that could not be run at all is **Inconclusive**.

**Evidence to upload on the audit**

- The restore log with start and finish times.
- The link failover test record.
- The generator log extract.
- Supplier hosting confirmations.

If the result is Fail, link the audit to the risk above so the failure shows on the risk register.

## Review cadence

| What | How often | Who | Where |
| --- | --- | --- | --- |
| Resource record check | Each term | Head of IT | Asset Management (AI system assets) |
| Computing and recovery check (the audit) | Every 90 days, raised 14 days ahead | Head of IT, with the bursar | Compliance → Manage Audits (Active Audits) |
| Model backup | After each retraining and at least monthly | Head of IT | Outside SimpleRisk (backup system) |
| Risk management review | As the risk's Next Review Date sets it, at least each term | Bursar | Risk Management → Perform Reviews |

## Entering it in SimpleRisk

Follow the [eight steps in the README](../README.md#entering-an-example-in-simplerisk), using the tables above. For a portfolio, screenshot the control, the mitigation, the test and the first audit.
