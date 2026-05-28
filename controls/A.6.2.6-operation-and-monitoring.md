# A.6.2.6 AI system operation and monitoring

*ISO/IEC 42001:2023 Annex A · A.6 AI system life cycle · worked example in SimpleRisk Core · part of [the example set](../README.md)*

## Why this control

- **AI systems change once they are live.** A model retrained by a supplier, a new intake of learners or a change to the rubric can shift results without any warning.
- **Small signs show problems early.** A rise in teachers overriding AI-02 bands, or a drop in AI-01 flags for one year group, is the first sign something has gone wrong.
- **The chatbot speaks to the public every day.** Wrong answers from AI-03 about admissions or fees reach parents directly, so its conversations need regular sampling.

## The control

In plain words, A.6.2.6 asks the organisation to set out and record how each AI system is run and watched while in use, so that faults, drift and misuse are spotted and dealt with. In SimpleRisk the control is entered under **Governance → Define Control Frameworks → Create Controls**.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Control Short Name | AI system operation and monitoring |
| Control Long Name | Each AI system in use is monitored against set measures each month, with problems logged and acted on |
| Control Number | A.6.2.6 |
| Control Description | Each system owner keeps a short monitoring sheet with measures and thresholds, for example AI-02 override rate, AI-01 flags by year group and gender, AI-03 hand-over rate and a sample of conversations, AI-06 use logged against the staff instruction, and AI-05 suggestion take-up. The sheet is reviewed monthly and breaches are raised as incidents or changes. |
| Supplemental Guidance | Pick three to five measures per system that a busy owner can read in under an hour. Set a threshold that triggers action for each. Ask suppliers for a dashboard or monthly export rather than building one. Report a summary to the AI working group each term. |
| Control Class · Phase · Family · Priority | Technical · Measure · AI system life cycle · High |
| Mapped Control Frameworks | ISO/IEC 42001:2023, mapped by Add Mapping |
| Mitigation Percent | 25 |

**AI systems this example touches:** [AI-01 Learner progress early-warning analytics](../ai-systems/README.md#ai-01), [AI-02 AI marking and feedback assistant](../ai-systems/README.md#ai-02), [AI-03 Website enquiry chatbot](../ai-systems/README.md#ai-03), [AI-05 Library reading recommender](../ai-systems/README.md#ai-05), [AI-06 AI-writing indicator in the plagiarism checker](../ai-systems/README.md#ai-06)

**Related:** ISO/IEC 27001:2022 A.8.6; A.8.16 · NIST AI RMF MEASURE 3; MANAGE 4 · ISO/IEC 23894:2023 6.6 ([crosswalk](../docs/framework-crosswalk.md))

## The linked AI risk

Entered under **Risk Management → Submit Risk**, with Classic scoring.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Subject | AI systems drift or fail in use and nobody notices until a learner or parent is affected |
| Category | AI operations |
| Site/Location | Main campus |
| Control Regulation · Control Number | ISO/IEC 42001:2023 · A.6.2.6 |
| Affected Assets | All AI systems in use, learner marks and flags, the school's public website |
| Owner | Deputy head (academic) (the Owner's Manager is the headteacher) |
| Risk Source | System |
| ISO/IEC 42001 Annex C reference | C.3.4 Risk sources related to machine learning |
| Risk Scoring Method | Classic |
| Current Likelihood | High: suppliers retrain models without notice, each new intake changes the data, and nobody reviews AI outputs as a whole today |
| Current Impact | Medium: drift would produce unfair flags or wrong feedback for a term or more, though teachers still make the final decisions |
| Risk Assessment | Once live, AI systems are left to run. If a supplier changes the AI-01 model, it may begin flagging far more learners in one year group, and form tutors lose trust or act on noise. AI-03 may start answering questions it should hand over, and AI-06 scores may be used against the staff instruction. Without monitoring, these problems run for a term before a complaint brings them to light. |

SimpleRisk has no field for the Annex C reference. Put it in the risk's Additional Notes, or add it as a custom field if you have the Customization Extra.

## The mitigation plan

Planned on the risk's **Mitigation** tab, with A.6.2.6 attached in the Mitigation controls card so a failed test shows against this risk.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Planning Strategy | Mitigate |
| Planned Mitigation Date | End of the current term |
| Mitigation Effort | Considerable |
| Mitigation Cost | Your lowest cost range (staff time) |
| Mitigation Owner · Team | System owners · Head of IT |
| Mitigation Percent | 25 |
| Current Solution | Problems are dealt with when staff report them. No measures or thresholds are set. |
| Security Requirements | A monitoring sheet per system with measures and thresholds; a monthly review by the system owner; breaches logged as incidents or changes; a termly summary to the AI working group; supplier exports agreed where needed. |
| Security Recommendations | Start with AI-02 and AI-06, the two high-risk systems teachers use daily, then extend to the others over one term. |
| Mitigation controls | A.6.2.6 AI system operation and monitoring |

## The compliance test

Defined under **Compliance → Define Tests**, against the A.6.2.6 control.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Test Name | Monthly AI monitoring check |
| Control Name | AI system operation and monitoring (A.6.2.6) |
| Tester · Additional Stakeholders | Head of IT · data protection lead |
| Schedule · Test Frequency | Interval · 30 days |
| Audit Lead-In Days | 7 |
| Objective | Show that each AI system in use was monitored this month against its measures, and that breaches were acted on. |
| Approximate Time | 2 hours |
| Tags | ai monitoring, operations |

**Test Steps**

1. Check that a monitoring sheet exists for each system in use or in pilot.
2. Open each sheet and confirm the review for the last month is completed and signed by the owner.
3. Read 20 AI-03 conversations from the last month and count answers that are wrong or should have been handed over.
4. List the threshold breaches recorded in the last month and check each has an incident or change reference.
5. Compare the AI-02 override rate and the AI-01 flag counts by year group with the previous month and note any change of more than 10 percentage points.

**Expected Results** (the pass criteria)

- Every system in use or in pilot has a monitoring sheet.
- 100% of monthly reviews are completed and signed.
- No more than 1 of the 20 AI-03 conversations contains a wrong answer or a missed hand-over.
- Every recorded breach has an incident or change reference.
- Any change of more than 10 percentage points has a written explanation or an open action.

Any missed criterion means **Fail**. A test that could not be run at all is **Inconclusive**.

**Evidence to upload on the audit**

- The monitoring sheets for the month.
- The AI-03 sample record with visitor details removed.
- The incident or change references for each breach.

If the result is Fail, link the audit to the risk above so the failure shows on the risk register.

## Review cadence

| What | How often | Who | Where |
| --- | --- | --- | --- |
| Monitoring review | Monthly | Each system owner | Outside SimpleRisk (monitoring sheets) |
| Monitoring check (the audit) | Every 30 days, raised 7 days ahead | Head of IT, with the data protection lead | Compliance → Manage Audits (Active Audits) |
| Risk management review | As the risk's Next Review Date sets it, at least each term | Deputy head (academic) | Risk Management → Perform Reviews |
| Termly monitoring summary | Each term | Deputy head (academic) to the AI working group | Governance (control) and the working group minutes |

## Entering it in SimpleRisk

Follow the [eight steps in the README](../README.md#entering-an-example-in-simplerisk), using the tables above. For a portfolio, screenshot the control, the mitigation, the test and the first audit.
