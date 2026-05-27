# A.5.4 Assessing AI system impact on individuals or groups of individuals

*ISO/IEC 42001:2023 Annex A · A.5 Assessing impacts of AI systems · worked example in SimpleRisk Core · part of [the example set](../README.md)*

## Why this control

- **Some learners are more exposed than others.** The AI-writing indicator is more likely to misjudge learners writing in a second language or with a learning difficulty.
- **Advisory tools still shape decisions.** An early-warning flag can change how a teacher sees a learner, even if it decides nothing on its own.
- **Children are owed extra care.** Learners cannot easily challenge an AI output, so the school must look for harm on their behalf.

## The control

In plain words, A.5.4 asks the organisation to assess and record how an AI system may affect individuals and groups, including fairness, safety, privacy and their rights, during the system's life cycle. In SimpleRisk the control is entered under **Governance → Define Control Frameworks → Create Controls**.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Control Short Name | Assessing AI system impact on individuals or groups of individuals |
| Control Long Name | Each AI system's effect on learners and groups of learners is assessed and checked with real outcome data |
| Control Number | A.5.4 |
| Control Description | Each full impact assessment considers the effect on individuals and groups: fairness across gender, home language, learning support needs and year group; privacy; wellbeing; and the right not to be subject to a decision based solely on automated processing under s25 of the Cyber and Data Protection Act [Chapter 12:07]. For systems in use, the owner checks outcome data by group each term. |
| Supplemental Guidance | Involve the learning support lead in every assessment for systems used with learners. Use group outcome checks the school can run itself: compare AI-06 high scores and AI-01 flags across home language and learning support groups, and investigate any group rate more than 1.5 times the overall rate. Keep learning support data out of the AI systems; use it only for the check. |
| Control Class · Phase · Family · Priority | Administrative · Measure · Assessing impacts of AI systems · High |
| Mapped Control Frameworks | ISO/IEC 42001:2023, mapped by Add Mapping |
| Mitigation Percent | 40 |

**AI systems this example touches:** [AI-01 Learner progress early-warning analytics](../ai-systems/README.md#ai-01), [AI-02 AI marking and feedback assistant](../ai-systems/README.md#ai-02), [AI-05 Library reading recommender](../ai-systems/README.md#ai-05), [AI-06 AI-writing indicator in the plagiarism checker](../ai-systems/README.md#ai-06), [AI-07 Facial recognition attendance (proposed)](../ai-systems/README.md#ai-07)

**Related:** ISO/IEC 27001:2022 A.5.34 · NIST AI RMF MAP 5; MEASURE 2 · ISO/IEC 23894:2023 6.4.2; 6.4.3 ([crosswalk](../docs/framework-crosswalk.md))

## The linked AI risk

Entered under **Risk Management → Submit Risk**, with Classic scoring.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Subject | An AI system treats some groups of learners unfairly and no one notices |
| Category | AI fairness |
| Site/Location | Main campus |
| Control Regulation · Control Number | ISO/IEC 42001:2023 · A.5.4 |
| Affected Assets | Learners in Forms 1 to 6, especially those with learning support needs or a second home language; misconduct and support decisions |
| Owner | Deputy head (academic), as AI governance lead (the Owner's Manager is the headteacher) |
| Risk Source | System |
| ISO/IEC 42001 Annex C reference | C.2.5 Fairness |
| Risk Scoring Method | Classic |
| Current Likelihood | High: the AI-writing indicator is known to give higher scores to plain, formulaic writing, which is common among second-language learners |
| Current Impact | Very High: a learner wrongly suspected of misconduct can lose marks, trust and confidence, and the school can breach s25 if a score is treated as the decision |
| Risk Assessment | No group outcome checks have been run. Two of the three learners questioned about AI use last term were learners with learning support plans. The early-warning analytics may flag learners who miss homework because of family duties or poor connectivity at home. Without group checks, unfair patterns stay hidden and fall on learners least able to challenge them. Learning support information is sensitive data under s11 and must be handled with care during the check. |

SimpleRisk has no field for the Annex C reference. Put it in the risk's Additional Notes, or add it as a custom field if you have the Customization Extra.

## The mitigation plan

Planned on the risk's **Mitigation** tab, with A.5.4 attached in the Mitigation controls card so a failed test shows against this risk.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Planning Strategy | Mitigate |
| Planned Mitigation Date | End of the current term |
| Mitigation Effort | Considerable |
| Mitigation Cost | Your lowest cost range (staff time) |
| Mitigation Owner · Team | Deputy head (academic) · learning support lead |
| Mitigation Percent | 40 |
| Current Solution | Assessments mention fairness in general terms. No group outcome checks. AI-06 restricted to indicator use only. |
| Security Requirements | Individual and group impacts assessed in each full assessment; the learning support lead involved for systems used with learners; termly group outcome checks for AI-01, AI-02 and AI-06; a 1.5 times threshold for investigation; human review recorded for every decision informed by AI; s25 rights explained to learners and parents. |
| Security Recommendations | Review every AI-06 case that led to a misconduct conversation in the last year with the learning support lead before the first group check, to set a baseline. |
| Mitigation controls | A.5.4 Assessing AI system impact on individuals or groups of individuals |

## The compliance test

Defined under **Compliance → Define Tests**, against the A.5.4 control.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Test Name | Termly group outcome check |
| Control Name | Assessing AI system impact on individuals or groups of individuals (A.5.4) |
| Tester · Additional Stakeholders | Learning support lead · data protection lead |
| Schedule · Test Frequency | Interval · 90 days |
| Audit Lead-In Days | 14 |
| Objective | Show that individual and group impacts are assessed and that AI outputs do not fall unfairly on any group of learners. |
| Approximate Time | 4 hours |
| Tags | fairness, impact assessment, learners |

**Test Steps**

1. Open the full assessments for AI-01, AI-02, AI-05 and AI-06 and check each has a section on individual and group impacts signed by the learning support lead.
2. Export the AI-01 flags and AI-06 high scores for the term and calculate the rate for each group: gender, home language, learning support, year group.
3. Compare each group's rate with the overall rate and list any group above 1.5 times the overall rate.
4. For each listed group, check that an investigation was opened and its outcome recorded.
5. Sample 10 AI-06 cases that led to a conversation with a learner and check each records human review and evidence other than the score.

**Expected Results** (the pass criteria)

- All four assessments include a signed individual and group impact section.
- Group rates are calculated for every group named in the process.
- Every group above 1.5 times the overall rate has an investigation with a recorded outcome.
- All 10 sampled AI-06 cases show human review and at least one piece of evidence other than the score.

Any missed criterion means **Fail**. A test that could not be run at all is **Inconclusive**.

**Evidence to upload on the audit**

- The group outcome calculation, with no learner names.
- Investigation records for any group above threshold.
- The 10 sampled case records with names masked.
- Signed assessment pages.

If the result is Fail, link the audit to the risk above so the failure shows on the risk register.

## Review cadence

| What | How often | Who | Where |
| --- | --- | --- | --- |
| Group outcome check (the audit) | Every 90 days, raised 14 days ahead | Learning support lead, with the data protection lead | Compliance → Manage Audits (Active Audits) |
| Impact assessment review | Once a year, and on any significant change | AI working group | Governance (control) and the IA record |
| Risk management review | As the risk's Next Review Date sets it, at least each term | Headteacher | Risk Management → Perform Reviews |
| Case review for misconduct | Each AI-06 case before any sanction | Head of department, with the deputy head (academic) | Outside SimpleRisk (academic honesty records) |

## Entering it in SimpleRisk

Follow the [eight steps in the README](../README.md#entering-an-example-in-simplerisk), using the tables above. For a portfolio, screenshot the control, the mitigation, the test and the first audit.
