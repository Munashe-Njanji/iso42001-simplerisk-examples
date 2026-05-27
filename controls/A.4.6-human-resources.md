# A.4.6 Human resources

*ISO/IEC 42001:2023 Annex A · A.4 Resources for AI systems · worked example in SimpleRisk Core · part of [the example set](../README.md)*

## Why this control

- **Using AI well takes skill.** A teacher who does not know the AI-writing indicator's error rate may treat a high score as proof.
- **The IT team is very small.** If the one person who built the recommender leaves, nobody else can maintain it.
- **Oversight needs people with time, not just titles.** The AI governance lead and system owners need hours set aside to do the work.

## The control

In plain words, A.4.6 asks the organisation to record the people and competences it needs for its AI systems, across development, use, oversight and support. In SimpleRisk the control is entered under **Governance → Define Control Frameworks → Create Controls**.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Control Short Name | Human resources |
| Control Long Name | The skills each AI role needs are recorded, gaps are trained and key people have cover |
| Control Number | A.4.6 |
| Control Description | A competence matrix lists the skills each AI role needs (system owner, user, developer, data protection reviewer, impact assessor) and records each person's training. Gaps are closed through training within one term. Every system that depends on one person has a named, trained backup. |
| Supplemental Guidance | Keep the training short and specific: a 30-minute session on the AI-writing indicator's limits for every teacher who sees it, a session on prompt rules for AI-04 users, and paired working on AI-05 so a second person can maintain it. Record time allowed for the AI governance lead in the timetable. |
| Control Class · Phase · Family · Priority | Administrative · Map · Resources for AI systems · High |
| Mapped Control Frameworks | ISO/IEC 42001:2023, mapped by Add Mapping |
| Mitigation Percent | 25 |

**AI systems this example touches:** [AI-01 Learner progress early-warning analytics](../ai-systems/README.md#ai-01), [AI-02 AI marking and feedback assistant](../ai-systems/README.md#ai-02), [AI-04 Staff generative AI assistant](../ai-systems/README.md#ai-04), [AI-05 Library reading recommender](../ai-systems/README.md#ai-05), [AI-06 AI-writing indicator in the plagiarism checker](../ai-systems/README.md#ai-06)

**Related:** ISO/IEC 27001:2022 7.2; A.6.3 · NIST AI RMF GOVERN 2; GOVERN 3 · ISO/IEC 23894:2023 5.4.4 ([crosswalk](../docs/framework-crosswalk.md))

## The linked AI risk

Entered under **Risk Management → Submit Risk**, with Classic scoring.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Subject | Staff lack the skills to use and oversee AI, and key knowledge sits with one person |
| Category | AI people and skills |
| Site/Location | Main campus |
| Control Regulation · Control Number | ISO/IEC 42001:2023 · A.4.6 |
| Affected Assets | Staff competence, the in-house recommender, fairness of judgements based on AI outputs |
| Owner | Deputy head (academic), as AI governance lead (the Owner's Manager is the headteacher) |
| Risk Source | People |
| ISO/IEC 42001 Annex C reference | C.2.2 AI expertise |
| Risk Scoring Method | Classic |
| Current Likelihood | High: only a third of teachers using AI tools have had any training and the recommender has one developer |
| Current Impact | Medium: untrained use leads to over-trust in outputs, and losing the developer stalls AI-05, though no system would harm learners directly |
| Risk Assessment | Most teachers learned the AI tools by trial. Several do not know that the AI-writing indicator can misjudge learners writing in a second language. The recommender was built by one member of the IT team and nobody else understands its code. The AI governance lead has no time set aside for the role. |

SimpleRisk has no field for the Annex C reference. Put it in the risk's Additional Notes, or add it as a custom field if you have the Customization Extra.

## The mitigation plan

Planned on the risk's **Mitigation** tab, with A.4.6 attached in the Mitigation controls card so a failed test shows against this risk.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Planning Strategy | Mitigate |
| Planned Mitigation Date | End of the current term |
| Mitigation Effort | Considerable |
| Mitigation Cost | A middle cost range (training time and short courses) |
| Mitigation Owner · Team | Deputy head (academic) · Head of IT |
| Mitigation Percent | 25 |
| Current Solution | Informal learning only. No competence matrix. Single developer for AI-05. |
| Security Requirements | A competence matrix for all AI roles; training records; gaps closed within one term; a trained backup for every single-person dependency; timetabled time for the AI governance lead; training at induction for new staff. |
| Security Recommendations | Include the AI-writing indicator session in the September induction day so new teachers learn its limits before they see their first score. |
| Mitigation controls | A.4.6 Human resources |

## The compliance test

Defined under **Compliance → Define Tests**, against the A.4.6 control.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Test Name | AI competence and cover check |
| Control Name | Human resources (A.4.6) |
| Tester · Additional Stakeholders | Bursar · learning support lead |
| Schedule · Test Frequency | Interval · 365 days |
| Audit Lead-In Days | 30 |
| Objective | Show that people in AI roles have the skills listed for them and that no AI system depends on one untrained person. |
| Approximate Time | 2 hours |
| Tags | ai skills, training, competence |

**Test Steps**

1. Open the competence matrix and count the role holders with every required training recorded.
2. Compare the list of AI-06 users in the learning platform with the training record for the indicator session.
3. For each system, check whether the owner and a backup are both trained, and note any system with only one trained person.
4. Ask the AI-05 backup to make and deploy a small documented change to the recommender with the main developer absent.
5. Ask five teachers who use AI-06 to state one limit of the AI-writing indicator.

**Expected Results** (the pass criteria)

- At least 90% of role holders have all required training recorded.
- 100% of current AI-06 users have completed the indicator session.
- Every system has at least two trained people.
- The AI-05 backup completes the change without help.
- At least four of the five teachers state a correct limit.

Any missed criterion means **Fail**. A test that could not be run at all is **Inconclusive**.

**Evidence to upload on the audit**

- The competence matrix with training dates.
- The AI-06 user list and training record comparison.
- The AI-05 change record made by the backup.
- Interview notes signed by the tester.

If the result is Fail, link the audit to the risk above so the failure shows on the risk register.

## Review cadence

| What | How often | Who | Where |
| --- | --- | --- | --- |
| Training delivery | At induction and when a new AI system or role is added | Deputy head (academic) | Outside SimpleRisk (training records) |
| Competence check (the audit) | Every 365 days, raised 30 days ahead | Bursar, with the learning support lead | Compliance → Manage Audits (Active Audits) |
| Matrix review | Each term | AI working group | Governance (control) |
| Risk management review | As the risk's Next Review Date sets it, at least each term | Headteacher | Risk Management → Perform Reviews |

## Entering it in SimpleRisk

Follow the [eight steps in the README](../README.md#entering-an-example-in-simplerisk), using the tables above. For a portfolio, screenshot the control, the mitigation, the test and the first audit.
