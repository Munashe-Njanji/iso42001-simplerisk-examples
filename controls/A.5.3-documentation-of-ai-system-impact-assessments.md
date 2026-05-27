# A.5.3 Documentation of AI system impact assessments

*ISO/IEC 42001:2023 Annex A · A.5 Assessing impacts of AI systems · worked example in SimpleRisk Core · part of [the example set](../README.md)*

## Why this control

- **An assessment no one can find did not happen.** If a parent asks why the school rejected facial recognition, the reasons must be on record.
- **Later reviews build on earlier ones.** When the marking assistant moves from pilot to full use, its owner needs to see what the pilot assessment found.
- **Records show the school acted with care.** Kept assessments are the school's evidence if a decision about AI is ever challenged.

## The control

In plain words, A.5.3 asks the organisation to document the results of its AI system impact assessments and keep them for a defined period. In SimpleRisk the control is entered under **Governance → Define Control Frameworks → Create Controls**.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Control Short Name | Documentation of AI system impact assessments |
| Control Long Name | Impact assessment results are recorded in a standard form and kept for a set period |
| Control Number | A.5.3 |
| Control Description | Every impact assessment (IA-01 to IA-07 and later ones) is recorded on the standard form with its scope, participants, impacts found, ratings, measures agreed, residual impact, approval and review date. Records are kept in one controlled folder for the life of the system plus three years, and a short summary is published for systems used with learners. |
| Supplemental Guidance | Give each assessment the IA number that matches its system. Keep earlier versions when an assessment is reviewed so the history is visible. Link each record to its SimpleRisk risk so the two stay in step. |
| Control Class · Phase · Family · Priority | Administrative · Map · Assessing impacts of AI systems · Medium |
| Mapped Control Frameworks | ISO/IEC 42001:2023, mapped by Add Mapping |
| Mitigation Percent | 50 |

**AI systems this example touches:** [AI-01 Learner progress early-warning analytics](../ai-systems/README.md#ai-01), [AI-02 AI marking and feedback assistant](../ai-systems/README.md#ai-02), [AI-03 Website enquiry chatbot](../ai-systems/README.md#ai-03), [AI-04 Staff generative AI assistant](../ai-systems/README.md#ai-04), [AI-05 Library reading recommender](../ai-systems/README.md#ai-05), [AI-06 AI-writing indicator in the plagiarism checker](../ai-systems/README.md#ai-06), [AI-07 Facial recognition attendance (proposed)](../ai-systems/README.md#ai-07)

**Related:** ISO/IEC 27001:2022 7.5; A.5.33 · NIST AI RMF MAP 5; MANAGE 4 · ISO/IEC 23894:2023 6.7 ([crosswalk](../docs/framework-crosswalk.md))

## The linked AI risk

Entered under **Risk Management → Submit Risk**, with Classic scoring.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Subject | Impact assessment results are lost, incomplete or out of date |
| Category | AI impact |
| Site/Location | Main campus |
| Control Regulation · Control Number | ISO/IEC 42001:2023 · A.5.3 |
| Affected Assets | Impact assessment records IA-01 to IA-07, the school's ability to explain its AI decisions |
| Owner | Data protection lead (the Owner's Manager is the deputy head (academic)) |
| Risk Source | Process |
| ISO/IEC 42001 Annex C reference | C.2.11 Transparency and explainability |
| Risk Scoring Method | Classic |
| Current Likelihood | Low: assessments are now done on a standard form, though older ones were in emails |
| Current Impact | Medium: a missing record leaves the school unable to explain a decision to a parent, governor or auditor |
| Risk Assessment | The early assessments for AI-01 and AI-06 were written in email threads and in meeting notes. Some lack an approval or review date. If the deputy head (academic) left, the reasoning behind keeping the AI-writing indicator with restrictions would be hard to reconstruct. |

SimpleRisk has no field for the Annex C reference. Put it in the risk's Additional Notes, or add it as a custom field if you have the Customization Extra.

## The mitigation plan

Planned on the risk's **Mitigation** tab, with A.5.3 attached in the Mitigation controls card so a failed test shows against this risk.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Planning Strategy | Mitigate |
| Planned Mitigation Date | End of the current term |
| Mitigation Effort | Trivial |
| Mitigation Cost | Your lowest cost range (staff time) |
| Mitigation Owner · Team | Data protection lead |
| Mitigation Percent | 50 |
| Current Solution | Standard form in use for new assessments. Two older assessments not yet transferred. |
| Security Requirements | Every assessment on the standard form; one controlled folder; version history kept; retention of system life plus three years; a link to the matching SimpleRisk risk; published summaries for systems used with learners. |
| Security Recommendations | Transfer the AI-01 and AI-06 assessments to the standard form this term, recording who took the original decisions. |
| Mitigation controls | A.5.3 Documentation of AI system impact assessments |

## The compliance test

Defined under **Compliance → Define Tests**, against the A.5.3 control.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Test Name | Impact assessment records check |
| Control Name | Documentation of AI system impact assessments (A.5.3) |
| Tester · Additional Stakeholders | Data protection lead · exams officer |
| Schedule · Test Frequency | Interval · 90 days |
| Audit Lead-In Days | 14 |
| Objective | Show that every impact assessment is complete, findable, current and linked to its risk. |
| Approximate Time | 1 hour |
| Tags | impact assessment, records |

**Test Steps**

1. List the systems in the inventory and find the matching IA record in the controlled folder for each.
2. Check each record has scope, participants, impacts, ratings, measures, residual impact, approval and review date.
3. Check each review date and note any assessment past its review date.
4. Open the matching SimpleRisk risk for three records and confirm they reference each other.
5. Open the school website and check a summary is published for each system used with learners.

**Expected Results** (the pass criteria)

- Every system in the inventory, including rejected AI-07, has an IA record in the controlled folder.
- 100% of records have all eight fields completed.
- No assessment is more than 30 days past its review date.
- All three sampled records and risks cross-reference each other.
- Summaries are published for AI-01, AI-02, AI-05 and AI-06.

Any missed criterion means **Fail**. A test that could not be run at all is **Inconclusive**.

**Evidence to upload on the audit**

- A listing of the controlled folder with record dates.
- Completed field checklist for each record.
- Screenshots of the published summaries.

If the result is Fail, link the audit to the risk above so the failure shows on the risk register.

## Review cadence

| What | How often | Who | Where |
| --- | --- | --- | --- |
| Record completion | When each assessment is approved or reviewed | Data protection lead | Governance (control) document and the controlled folder |
| Records check (the audit) | Every 90 days, raised 14 days ahead | Data protection lead, with the exams officer | Compliance → Manage Audits (Active Audits) |
| Summary publication | Within 30 days of approval | Deputy head (academic) | Outside SimpleRisk (school website) |
| Risk management review | As the risk's Next Review Date sets it, at least once a year | Deputy head (academic) | Risk Management → Perform Reviews |

## Entering it in SimpleRisk

Follow the [eight steps in the README](../README.md#entering-an-example-in-simplerisk), using the tables above. For a portfolio, screenshot the control, the mitigation, the test and the first audit.
