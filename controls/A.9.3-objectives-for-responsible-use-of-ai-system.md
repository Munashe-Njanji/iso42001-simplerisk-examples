# A.9.3 Objectives for responsible use of AI system

*ISO/IEC 42001:2023 Annex A · A.9 Use of AI systems · worked example in SimpleRisk Core · part of [the example set](../README.md)*

## Why this control

- **Good intentions need numbers.** Saying AI is used fairly means little unless the school checks, for example, whether AI-01 flags fall evenly across boys and girls and across year groups.
- **Objectives guide the working group.** Clear targets tell the AI working group what to report to governors each term.
- **They catch drift.** A rising share of AI-06 cases ending with no finding, or of AI-02 bands accepted unchanged, shows something needs attention.

## The control

In plain words, A.9.3 asks the organisation to set and record objectives that guide the responsible use of its AI systems. In SimpleRisk the control is entered under **Governance → Define Control Frameworks → Create Controls**.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Control Short Name | Objectives for responsible use of AI system |
| Control Long Name | Measurable responsible use objectives are set, tracked and reported to governors each term |
| Control Number | A.9.3 |
| Control Description | The AI working group sets responsible use objectives for each AI system in use, each with a measure, a target and an owner, and reports progress to the governing body each term. Objectives cover fairness, human oversight, privacy and learner wellbeing. |
| Supplemental Guidance | Pick a few objectives that matter: AI-01 flag rates by gender and year group within 5 percentage points of the cohort rate; 100% of AI-02 marks with a recorded teacher decision; no learner personal data found in a termly sample of AI-04 prompts; no AI-06 case taken forward without other evidence. Review targets each year and drop ones that no longer tell you anything. |
| Control Class · Phase · Family · Priority | Administrative · Measure · Use of AI systems · Medium |
| Mapped Control Frameworks | ISO/IEC 42001:2023, mapped by Add Mapping |
| Mitigation Percent | 25 |

**AI systems this example touches:** [AI-01 Learner progress early-warning analytics](../ai-systems/README.md#ai-01), [AI-02 AI marking and feedback assistant](../ai-systems/README.md#ai-02), [AI-04 Staff generative AI assistant](../ai-systems/README.md#ai-04), [AI-06 AI-writing indicator in the plagiarism checker](../ai-systems/README.md#ai-06)

**Related:** ISO/IEC 27001:2022 6.2 · NIST AI RMF MANAGE 2 · ISO/IEC 23894:2023 5.4.2 ([crosswalk](../docs/framework-crosswalk.md))

## The linked AI risk

Entered under **Risk Management → Submit Risk**, with Classic scoring.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Subject | AI use drifts from the school's values because nobody measures it |
| Category | AI use |
| Site/Location | Main campus |
| Control Regulation · Control Number | ISO/IEC 42001:2023 · A.9.3 |
| Affected Assets | AI-01 flags, AI-02 marks, AI-04 prompt samples, AI-06 cases, governor oversight |
| Owner | Deputy head (academic), as AI governance lead (the Owner's Manager is the headteacher) |
| Risk Source | Process |
| ISO/IEC 42001 Annex C reference | C.2.5 Fairness |
| Risk Scoring Method | Classic |
| Current Likelihood | Medium: the school reviews exam results by group but has never looked at AI outputs that way |
| Current Impact | Medium: a quiet bias in flags or scores could affect some groups of learners for terms before anyone sees it |
| Risk Assessment | The AI policy says AI will be used fairly and with human oversight, but there are no measures. If AI-01 flags boys more often than girls with the same marks, or AI-06 scores run higher for learners writing in a second language, nobody would know. Governors receive no figures and cannot hold the school to its own policy. |

SimpleRisk has no field for the Annex C reference. Put it in the risk's Additional Notes, or add it as a custom field if you have the Customization Extra.

## The mitigation plan

Planned on the risk's **Mitigation** tab, with A.9.3 attached in the Mitigation controls card so a failed test shows against this risk.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Planning Strategy | Mitigate |
| Planned Mitigation Date | End of the current term |
| Mitigation Effort | Minor |
| Mitigation Cost | Your lowest cost range (staff time) |
| Mitigation Owner · Team | Deputy head (academic) · AI working group |
| Mitigation Percent | 25 |
| Current Solution | The AI policy states principles. No objectives, measures or reports. |
| Security Requirements | Written objectives with measures, targets and owners for each AI system in use; termly data collection; a termly report to governors; a yearly review of the objectives. |
| Security Recommendations | Include learners writing in English as a second language in the AI-06 fairness measure, since AI-writing indicators can score such writing differently. |
| Mitigation controls | A.9.3 Objectives for responsible use of AI system |

## The compliance test

Defined under **Compliance → Define Tests**, against the A.9.3 control.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Test Name | Termly responsible use objectives check |
| Control Name | Objectives for responsible use of AI system (A.9.3) |
| Tester · Additional Stakeholders | Head of IT |
| Schedule · Test Frequency | Interval · 90 days |
| Audit Lead-In Days | 14 |
| Objective | Show that responsible use objectives are set, measured and reported, and that missed targets lead to action. |
| Approximate Time | 2 hours |
| Tags | objectives, fairness, ai governance |

**Test Steps**

1. Open the objectives register and confirm each AI system in use has objectives with a measure, target and owner.
2. Recalculate the AI-01 flag rate by gender and by year group from the term's flag export.
3. Check the values in the latest governors' report against the source data for three objectives.
4. List every objective that missed its target last term and find the recorded action.
5. Find the AI working group minute recording the last yearly review of the objectives.

**Expected Results** (the pass criteria)

- Every AI system in use has at least two objectives, each with a measure, target and owner.
- AI-01 flag rates for each gender and year group are within 5 percentage points of the cohort rate, or the gap is recorded with an action.
- All three checked values match the source data.
- Every missed target has a recorded action with an owner and a date.
- The objectives were reviewed within the last 12 months.

Any missed criterion means **Fail**. A test that could not be run at all is **Inconclusive**.

**Evidence to upload on the audit**

- The objectives register.
- The recalculated AI-01 flag rate table.
- The governors' report with the source data comparison.
- AI working group minutes showing actions and the yearly review.

If the result is Fail, link the audit to the risk above so the failure shows on the risk register.

## Review cadence

| What | How often | Who | Where |
| --- | --- | --- | --- |
| Objectives review | Once a year | AI working group, noted by governors | Governance (control) |
| Objectives check (the audit) | Every 90 days, raised 14 days ahead | Head of IT | Compliance → Manage Audits (Active Audits) |
| Risk management review | As the risk's Next Review Date sets it, at least each term | Headteacher | Risk Management → Perform Reviews |
| Governor report | Each term | Deputy head (academic) | Outside SimpleRisk (governors' papers) |

## Entering it in SimpleRisk

Follow the [eight steps in the README](../README.md#entering-an-example-in-simplerisk), using the tables above. For a portfolio, screenshot the control, the mitigation, the test and the first audit.
