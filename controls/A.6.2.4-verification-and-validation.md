# A.6.2.4 AI system verification and validation

*ISO/IEC 42001:2023 Annex A · A.6 AI system life cycle · worked example in SimpleRisk Core · part of [the example set](../README.md)*

## Why this control

- **An AI-writing score can wrongly accuse a child.** The indicator in the plagiarism checker (AI-06) is known to score some honest writing, often by learners writing in a second language, as likely AI-written.
- **Teachers need to know the marking assistant agrees with them.** If AI-02's suggested bands drift from the rubric, teachers either waste time correcting them or start trusting them too much.
- **The school must test what it builds and what it buys.** AI-05 is tested by the IT team; supplier systems are tested on the school's own data before they are trusted.

## The control

In plain words, A.6.2.4 asks the organisation to set and record how it will check that each AI system meets its requirements and works as intended in its real setting, and to carry out those checks before and after release. In SimpleRisk the control is entered under **Governance → Define Control Frameworks → Create Controls**.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Control Short Name | AI system verification and validation |
| Control Long Name | Each AI system is verified against its requirements and validated on the school's own data before use and after major change |
| Control Number | A.6.2.4 |
| Control Description | For every AI system, the system owner keeps a test plan with acceptance criteria linked to the requirements. Tests run on local data before go-live, after major supplier updates or retraining, and once a term for high-risk systems. Results and decisions are recorded. |
| Supplemental Guidance | Test supplier systems on the school's own work, not the supplier's sample. For AI-02, compare suggested bands with the teacher's final mark on a sample of scripts. For AI-06, run the indicator on writing known to be human, including work by learners writing in a second language. For AI-05, check the fairness objectives as well as accuracy. Record every failed criterion with a decision: fix, accept with a reason, or stop. |
| Control Class · Phase · Family · Priority | Technical · Measure · AI system life cycle · High |
| Mapped Control Frameworks | ISO/IEC 42001:2023, mapped by Add Mapping |
| Mitigation Percent | 20 |

**AI systems this example touches:** [AI-01 Learner progress early-warning analytics](../ai-systems/README.md#ai-01), [AI-02 AI marking and feedback assistant](../ai-systems/README.md#ai-02), [AI-05 Library reading recommender](../ai-systems/README.md#ai-05), [AI-06 AI-writing indicator in the plagiarism checker](../ai-systems/README.md#ai-06)

**Related:** ISO/IEC 27001:2022 A.8.29 · NIST AI RMF MEASURE 1; MEASURE 2 · ISO/IEC 23894:2023 6.4.3; 6.6 ([crosswalk](../docs/framework-crosswalk.md))

## The linked AI risk

Entered under **Risk Management → Submit Risk**, with Classic scoring.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Subject | AI systems are trusted without evidence that they work on the school's own learners and work |
| Category | AI performance |
| Site/Location | Main campus |
| Control Regulation · Control Number | ISO/IEC 42001:2023 · A.6.2.4 |
| Affected Assets | Marking assistant (AI-02), AI-writing indicator (AI-06), early-warning analytics (AI-01), reading recommender (AI-05), learner marks and misconduct records |
| Owner | Deputy head (academic) (the Owner's Manager is the headteacher) |
| Risk Source | System |
| ISO/IEC 42001 Annex C reference | C.2.8 Robustness |
| Risk Scoring Method | Classic |
| Current Likelihood | High: supplier systems were switched on with default settings and have never been tested on the school's own scripts or learners |
| Current Impact | Very High: a false AI-writing score could lead to a misconduct finding against a learner, and wrong mark bands could affect the reports parents receive |
| Risk Assessment | Neither AI-02 nor AI-06 has been checked against local work. A teacher who trusts an AI-06 score may accuse a learner who wrote honestly, and learners writing in a second language are more exposed. AI-02 may suggest bands one or two levels off the rubric, and AI-01 may flag too many or too few learners. With no test results, the school cannot defend any of these outputs if a parent complains. |

SimpleRisk has no field for the Annex C reference. Put it in the risk's Additional Notes, or add it as a custom field if you have the Customization Extra.

## The mitigation plan

Planned on the risk's **Mitigation** tab, with A.6.2.4 attached in the Mitigation controls card so a failed test shows against this risk.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Planning Strategy | Mitigate |
| Planned Mitigation Date | End of the current term |
| Mitigation Effort | Considerable |
| Mitigation Cost | A middle cost range (teacher time for second marking and test sets) |
| Mitigation Owner · Team | Deputy head (academic) · Head of IT · heads of department |
| Mitigation Percent | 20 |
| Current Solution | The suppliers' published accuracy figures are the only evidence. AI-06 is restricted by a staff instruction, but has not been tested locally. |
| Security Requirements | A test plan per system with acceptance criteria linked to numbered requirements; a local test set for each supplier system; tests before go-live, after major updates and each term for high-risk systems; a signed validation report; a decision recorded for each failed criterion. |
| Security Recommendations | Build the AI-06 test set from past work written in supervised lessons, which is known to be human, and include a fair share of learners writing in a second language. |
| Mitigation controls | A.6.2.4 AI system verification and validation |

## The compliance test

Defined under **Compliance → Define Tests**, against the A.6.2.4 control.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Test Name | Termly verification and validation check |
| Control Name | AI system verification and validation (A.6.2.4) |
| Tester · Additional Stakeholders | Head of IT · heads of department (English, history, geography) |
| Schedule · Test Frequency | Interval · 90 days |
| Audit Lead-In Days | 14 |
| Objective | Show that each AI system has a current test plan, has been tested on local data, and that failed criteria were acted on. |
| Approximate Time | 1 day |
| Tags | ai testing, validation |

**Test Steps**

1. Check that each system in the inventory has a test plan with acceptance criteria linked to its requirements.
2. Take 30 scripts from the AI-02 pilot marked this term and compare the suggested band with the teacher's final mark.
3. Run 20 pieces of writing produced in supervised lessons, at least 6 by learners writing in a second language, through the AI-06 indicator and note the scores.
4. Open the latest AI-05 test report and check the fairness measures from the responsible development objectives were tested.
5. List every failed criterion in the last validation reports and check each has a recorded decision.

**Expected Results** (the pass criteria)

- Every system in use or in pilot has a current test plan.
- For at least 85% of the 30 AI-02 scripts, the suggested band is within one band of the teacher's final mark.
- No more than 1 of the 20 known human pieces scores above the school's AI-06 review threshold.
- The AI-05 test report includes results for every fairness measure.
- 100% of failed criteria have a recorded decision with a name and date.

Any missed criterion means **Fail**. A test that could not be run at all is **Inconclusive**.

**Evidence to upload on the audit**

- The test plans with their requirement links.
- The AI-02 comparison sheet and the AI-06 score sheet, with learner names removed.
- The signed validation reports for the period.
- The log of failed criteria and decisions.

If the result is Fail, link the audit to the risk above so the failure shows on the risk register.

## Review cadence

| What | How often | Who | Where |
| --- | --- | --- | --- |
| Pre-release validation | Before go-live, after major supplier updates and after each retraining | System owner, with the Head of IT | Outside SimpleRisk (validation reports) |
| Validation check (the audit) | Every 90 days, raised 14 days ahead | Head of IT, with the heads of department | Compliance → Manage Audits (Active Audits) |
| Risk management review | As the risk's Next Review Date sets it, at least each term | Headteacher | Risk Management → Perform Reviews |
| Test plan review | Once a year, or when requirements change | AI working group | Governance (control) |

## Entering it in SimpleRisk

Follow the [eight steps in the README](../README.md#entering-an-example-in-simplerisk), using the tables above. For a portfolio, screenshot the control, the mitigation, the test and the first audit.
