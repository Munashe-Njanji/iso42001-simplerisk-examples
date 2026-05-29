# A.7.4 Quality of data for AI systems

*ISO/IEC 42001:2023 Annex A · A.7 Data for AI systems · worked example in SimpleRisk Core · part of [the example set](../README.md)*

## Why this control

- **Bad registers make false flags.** The early-warning analytics (AI-01) flags learners partly on attendance. A missed register or a late marks entry can flag a learner who is fine and miss one who is struggling.
- **The recommender is only as good as its scores.** About one in ten Form 1 learners has no reading-age score yet, and AI-05 may push them towards books that are too hard or too easy.
- **Quality has to be defined to be checked.** The school needs written measures such as completeness and timeliness, not a feeling that the data is good enough.

## The control

In plain words, A.7.4 asks the organisation to set quality requirements for the data used to build and run its AI systems and to make sure the data meets them. In SimpleRisk the control is entered under **Governance → Define Control Frameworks → Create Controls**.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Control Short Name | Quality of data for AI systems |
| Control Long Name | Data feeding AI systems meets written quality measures that are checked on a schedule |
| Control Number | A.7.4 |
| Control Description | The Head of IT sets quality measures for each AI dataset and feed (completeness, accuracy, timeliness and duplicates), checks them monthly for AI-01 and before each retraining for AI-05, and has errors corrected at source before they reach the model. |
| Supplemental Guidance | Pick three or four measures per dataset and give each a threshold. For AI-01: registers taken for at least 98% of lessons, marks entered within 10 school days of an assessment. For AI-05: no more than 5% missing reading-age scores in the training set and duplicates below 1%. For supplier systems, ask the supplier which data faults degrade the model and add them to the checks. Fix data in the source system, never by editing model inputs directly. |
| Control Class · Phase · Family · Priority | Technical · Measure · Data for AI systems · High |
| Mapped Control Frameworks | ISO/IEC 42001:2023, mapped by Add Mapping |
| Mitigation Percent | 25 |

**AI systems this example touches:** [AI-01 Learner progress early-warning analytics](../ai-systems/README.md#ai-01), [AI-02 AI marking and feedback assistant](../ai-systems/README.md#ai-02), [AI-05 Library reading recommender](../ai-systems/README.md#ai-05)

**Related:** ISO/IEC 27001:2022 None · NIST AI RMF MEASURE 2 · ISO/IEC 23894:2023 6.4.3 ([crosswalk](../docs/framework-crosswalk.md))

## The linked AI risk

Entered under **Risk Management → Submit Risk**, with Classic scoring.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Subject | Incomplete or late school data drives wrong AI flags and suggestions |
| Category | AI data management |
| Site/Location | Main campus |
| Control Regulation · Control Number | ISO/IEC 42001:2023 · A.7.4 |
| Affected Assets | Attendance registers, marks book, homework records, reading-age scores, AI-01 flags, AI-05 suggestions |
| Owner | Head of IT (the Owner's Manager is the headteacher) |
| Risk Source | System |
| ISO/IEC 42001 Annex C reference | C.2.3 Availability and quality of training and test data |
| Risk Scoring Method | Classic |
| Current Likelihood | High: registers are missed when cover teachers take lessons, and marks often go in weeks after a test |
| Current Impact | Medium: wrong flags waste tutor time or miss a learner who needs help, though a person always reviews the flag |
| Risk Assessment | AI-01 reads attendance, marks and homework completion. When registers are missing or marks are late, the model reads gaps as decline or as stability, and tutors get flags that are wrong. AI-05 was trained on a set where some learners have no reading-age score. Without written quality measures and regular checks, nobody notices until a parent or tutor questions an odd result. |

SimpleRisk has no field for the Annex C reference. Put it in the risk's Additional Notes, or add it as a custom field if you have the Customization Extra.

## The mitigation plan

Planned on the risk's **Mitigation** tab, with A.7.4 attached in the Mitigation controls card so a failed test shows against this risk.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Planning Strategy | Mitigate |
| Planned Mitigation Date | End of the current term |
| Mitigation Effort | Considerable |
| Mitigation Cost | A middle cost range (staff time and a data clean-up before the first AI-05 training run) |
| Mitigation Owner · Team | Head of IT · heads of department |
| Mitigation Percent | 25 |
| Current Solution | No data quality measures. The IT team fixes problems when a tutor reports a strange flag. |
| Security Requirements | Written quality measures and thresholds per AI dataset; a monthly AI-01 data quality report; a pre-training quality check for AI-05; a log of faults corrected at source; a named person in each department to fix marks book gaps. |
| Security Recommendations | Show register completion in the weekly staff bulletin so gaps are fixed before the monthly check. |
| Mitigation controls | A.7.4 Quality of data for AI systems |

## The compliance test

Defined under **Compliance → Define Tests**, against the A.7.4 control.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Test Name | Monthly AI data quality check |
| Control Name | Quality of data for AI systems (A.7.4) |
| Tester · Additional Stakeholders | Head of IT |
| Schedule · Test Frequency | Interval · 30 days |
| Audit Lead-In Days | 7 |
| Objective | Show that the data feeding AI-01 and AI-05 meets its written quality thresholds and that faults are corrected at source. |
| Approximate Time | 1.5 hours |
| Tags | data quality, ai data, analytics |

**Test Steps**

1. Run the register completion report for the last month and record the percentage of lessons with a register taken.
2. Pick 20 assessments from the marks book and count the school days between each assessment date and its marks entry.
3. Run the duplicate and missing-value queries on the current AI-05 training set.
4. Pick 10 AI-01 flags raised last month and check the underlying attendance and marks against the source records.
5. Open the data fault log and confirm each fault found last month was closed in the source system.

**Expected Results** (the pass criteria)

- Registers were taken for at least 98% of lessons.
- At least 18 of the 20 assessments had marks entered within 10 school days.
- The AI-05 training set has under 5% missing reading-age scores and under 1% duplicates.
- All 10 sampled flags match the source records, or any mismatch is logged as a fault.
- Every fault from last month is closed or has a fix date.

Any missed criterion means **Fail**. A test that could not be run at all is **Inconclusive**.

**Evidence to upload on the audit**

- The register completion and marks timeliness reports.
- The AI-05 data quality query output.
- The flag sample worksheet signed by the tester.
- The data fault log extract.

If the result is Fail, link the audit to the risk above so the failure shows on the risk register.

## Review cadence

| What | How often | Who | Where |
| --- | --- | --- | --- |
| Data quality measures review | Once a year, or when a system's inputs change | Head of IT with the AI working group | Governance (control) |
| Data quality check (the audit) | Every 30 days, raised 7 days ahead | Head of IT | Compliance → Manage Audits (Active Audits) |
| Risk management review | As the risk's Next Review Date sets it, at least each term | Headteacher | Risk Management → Perform Reviews |
| Fault correction | As faults are found | Heads of department and form tutors | Outside SimpleRisk (marks book and registers) |

## Entering it in SimpleRisk

Follow the [eight steps in the README](../README.md#entering-an-example-in-simplerisk), using the tables above. For a portfolio, screenshot the control, the mitigation, the test and the first audit.
