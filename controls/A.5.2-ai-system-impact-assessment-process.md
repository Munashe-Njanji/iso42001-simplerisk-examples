# A.5.2 AI system impact assessment process

*ISO/IEC 42001:2023 Annex A · A.5 Assessing impacts of AI systems · worked example in SimpleRisk Core · part of [the example set](../README.md)*

## Why this control

- **The process already proved its worth once.** The impact assessment on facial recognition attendance (AI-07) showed the harm outweighed the benefit before any camera was bought.
- **Not every tool needs the same depth.** A clear process sets when a short screening is enough and when a full assessment is needed, so staff time goes where the risk is.
- **Assessments must happen before use, not after.** A process tied to purchasing and project approval stops AI being adopted first and assessed later.

## The control

In plain words, A.5.2 asks the organisation to set up a process for assessing the possible consequences of AI systems for individuals, groups and society, across the system's life cycle. In SimpleRisk the control is entered under **Governance → Define Control Frameworks → Create Controls**.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Control Short Name | AI system impact assessment process |
| Control Long Name | A defined impact assessment process runs before any AI system is adopted or significantly changed |
| Control Number | A.5.2 |
| Control Description | The impact assessment process sets the triggers (new AI system, new use, significant change, supplier adding AI, a serious concern), a screening step, the criteria for a full assessment, who takes part, how impacts are rated, who approves, and when assessments are reviewed. No AI system is bought, built or switched on without a completed screening. |
| Supplemental Guidance | Use a one-page screening with five questions: does it process learner data, does it influence decisions about people, is it biometric, is it used with children, can its output be checked by a person. Any yes on the first four leads to a full assessment. Tie the screening to the bursar's purchase approval so it cannot be skipped. |
| Control Class · Phase · Family · Priority | Administrative · Map · Assessing impacts of AI systems · High |
| Mapped Control Frameworks | ISO/IEC 42001:2023, mapped by Add Mapping |
| Mitigation Percent | 45 |

**AI systems this example touches:** [AI-01 Learner progress early-warning analytics](../ai-systems/README.md#ai-01), [AI-02 AI marking and feedback assistant](../ai-systems/README.md#ai-02), [AI-03 Website enquiry chatbot](../ai-systems/README.md#ai-03), [AI-04 Staff generative AI assistant](../ai-systems/README.md#ai-04), [AI-05 Library reading recommender](../ai-systems/README.md#ai-05), [AI-06 AI-writing indicator in the plagiarism checker](../ai-systems/README.md#ai-06), [AI-07 Facial recognition attendance (proposed)](../ai-systems/README.md#ai-07)

**Related:** ISO/IEC 27001:2022 6.1.2 · NIST AI RMF MAP 1; MAP 5 · ISO/IEC 23894:2023 6.4 ([crosswalk](../docs/framework-crosswalk.md))

## The linked AI risk

Entered under **Risk Management → Submit Risk**, with Classic scoring.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Subject | AI systems are adopted or changed without their impact on learners being assessed |
| Category | AI impact |
| Site/Location | Main campus |
| Control Regulation · Control Number | ISO/IEC 42001:2023 · A.5.2 |
| Affected Assets | Learners and staff affected by AI systems, the purchasing process, the AI system inventory |
| Owner | Deputy head (academic), as AI governance lead (the Owner's Manager is the headteacher) |
| Risk Source | Process |
| ISO/IEC 42001 Annex C reference | C.3.3 Level of automation |
| Risk Scoring Method | Classic |
| Current Likelihood | Medium: the AI-07 assessment was done because the headteacher asked, not because a process required it |
| Current Impact | High: a tool that automates judgements about learners could be in use for a year before anyone weighs its harms |
| Risk Assessment | The school has assessed AI-07 and some other systems, but by request rather than by rule. There is no trigger linked to purchasing, so a department could subscribe to a new AI tool on a card. The AI-writing indicator was switched on by the supplier and only assessed after complaints. |

SimpleRisk has no field for the Annex C reference. Put it in the risk's Additional Notes, or add it as a custom field if you have the Customization Extra.

## The mitigation plan

Planned on the risk's **Mitigation** tab, with A.5.2 attached in the Mitigation controls card so a failed test shows against this risk.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Planning Strategy | Mitigate |
| Planned Mitigation Date | End of the current term |
| Mitigation Effort | Minor |
| Mitigation Cost | Your lowest cost range (staff time) |
| Mitigation Owner · Team | Deputy head (academic) · bursar |
| Mitigation Percent | 45 |
| Current Solution | Ad hoc assessments. No written process, no triggers, no screening form. |
| Security Requirements | A written impact assessment process with triggers, screening, full assessment criteria, participants, rating scale, approval and review; screening required before purchase approval; a review of every assessment at least once a year. |
| Security Recommendations | Include a learner and a parent voice in full assessments for systems used directly with learners, through the school council and the parents' association. |
| Mitigation controls | A.5.2 AI system impact assessment process |

## The compliance test

Defined under **Compliance → Define Tests**, against the A.5.2 control.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Test Name | Impact assessment process check |
| Control Name | AI system impact assessment process (A.5.2) |
| Tester · Additional Stakeholders | Bursar · data protection lead |
| Schedule · Test Frequency | Interval · 365 days |
| Audit Lead-In Days | 30 |
| Objective | Show that the impact assessment process is written, followed before adoption and linked to purchasing. |
| Approximate Time | 2 hours |
| Tags | impact assessment, process, ai |

**Test Steps**

1. Open the impact assessment process and check it states triggers, screening, full assessment criteria, participants, rating, approval and review.
2. List every AI system or AI feature added or changed in the last 12 months from the inventory and the change log.
3. For each, find the screening form and check it is dated before the go-live or purchase date.
4. Search the purchase records for the year for software or subscriptions described with AI terms and check each has a screening.
5. For each screening that met the full assessment criteria, check a full assessment exists and was approved.

**Expected Results** (the pass criteria)

- The process document covers all seven elements.
- 100% of AI systems or features added or changed in the period have a screening dated before go-live.
- No AI-related purchase in the period lacks a screening.
- Every screening that met the criteria led to an approved full assessment.

Any missed criterion means **Fail**. A test that could not be run at all is **Inconclusive**.

**Evidence to upload on the audit**

- The approved impact assessment process.
- Screening forms for the period with dates.
- The purchase record search results.

If the result is Fail, link the audit to the risk above so the failure shows on the risk register.

## Review cadence

| What | How often | Who | Where |
| --- | --- | --- | --- |
| Screening | Before any AI purchase, build, switch-on or significant change | System owner, with the deputy head (academic) | Outside SimpleRisk (screening form, linked to purchase approval) |
| Process check (the audit) | Every 365 days, raised 30 days ahead | Bursar, with the data protection lead | Compliance → Manage Audits (Active Audits) |
| Process review | Once a year with the AI policy | AI working group | Governance (control) |
| Risk management review | As the risk's Next Review Date sets it, at least each term | Headteacher | Risk Management → Perform Reviews |

## Entering it in SimpleRisk

Follow the [eight steps in the README](../README.md#entering-an-example-in-simplerisk), using the tables above. For a portfolio, screenshot the control, the mitigation, the test and the first audit.
