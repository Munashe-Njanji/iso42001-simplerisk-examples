# A.10.4 Customers

*ISO/IEC 42001:2023 Annex A · A.10 Third-party and customer relationships · worked example in SimpleRisk Core · part of [the example set](../README.md)*

## Why this control

- **The school provides AI too.** It is building the reading recommender (AI-05) for its own learners and runs the enquiry chatbot (AI-03) for the public, so it carries a provider's duties to those users.
- **Parents receive AI-assisted work.** Reports and feedback drafted with help from AI-02 or AI-04 go home, and parents should know where AI played a part.
- **Expectations must match reality.** Families should understand what AI-03 and AI-05 can do, what they cannot, and how to raise a problem.

## The control

In plain words, A.10.4 asks the organisation to take account of the needs and expectations of the people it provides AI systems or AI output to, as part of its responsible approach to AI. In SimpleRisk the control is entered under **Governance → Define Control Frameworks → Create Controls**.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Control Short Name | Customers |
| Control Long Name | Where the school provides AI or AI output to learners, parents or the public, their needs are met and limits are stated |
| Control Number | A.10.4 |
| Control Description | For AI-05, AI-03 and AI-assisted material sent to parents, the AI governance lead records who receives it, what they need and expect, what they are told and how they can raise a problem. The school states its responsibilities in the parent AI summary and the AI-03 and AI-05 notices, and checks each year that it meets them. |
| Supplemental Guidance | For AI-05, tell learners and parents that suggestions come from borrowing history and reading age, that learners can ignore them, and that parents can opt their child out. For AI-03, state that it answers from published pages only and cannot take payments or promise places. For reports and feedback, say in the parent summary that teachers may use AI to help draft, and that a teacher checks and owns every comment. Gather feedback each year from a small parent group. |
| Control Class · Phase · Family · Priority | Administrative · Manage · Third-party and customer relationships · Medium |
| Mapped Control Frameworks | ISO/IEC 42001:2023, mapped by Add Mapping |
| Mitigation Percent | 55 |

**AI systems this example touches:** [AI-02 AI marking and feedback assistant](../ai-systems/README.md#ai-02), [AI-03 Website enquiry chatbot](../ai-systems/README.md#ai-03), [AI-04 Staff generative AI assistant](../ai-systems/README.md#ai-04), [AI-05 Library reading recommender](../ai-systems/README.md#ai-05)

**Related:** ISO/IEC 27001:2022 A.5.14 · NIST AI RMF GOVERN 5; MANAGE 4 · ISO/IEC 23894:2023 6.2 ([crosswalk](../docs/framework-crosswalk.md))

## The linked AI risk

Entered under **Risk Management → Submit Risk**, with Classic scoring.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Subject | Learners, parents or the public rely on AI the school provides without knowing its limits |
| Category | AI transparency |
| Site/Location | Main campus |
| Control Regulation · Control Number | ISO/IEC 42001:2023 · A.10.4 |
| Affected Assets | AI-05 suggestions, AI-03 answers, AI-assisted reports and feedback, parent trust |
| Owner | Deputy head (academic), as AI governance lead (the Owner's Manager is the headteacher) |
| Risk Source | Process |
| ISO/IEC 42001 Annex C reference | C.2.11 Transparency and explainability |
| Risk Scoring Method | Classic |
| Current Likelihood | Low: AI-05 is not live yet and AI-03 answers only from published pages |
| Current Impact | Medium: a parent who relied on a wrong chatbot answer, or did not know AI helped draft a report, could lose trust in the school |
| Risk Assessment | The school is mostly an AI customer, but it also provides AI. AI-05 will give suggestions to Form 1 and 2 learners, AI-03 answers the public, and AI-assisted comments go home to parents. If these people are not told what the AI does and where its limits are, they may rely on a chatbot answer about admissions, feel misled about who wrote a report comment, or not know they can opt their child out of the recommender. |

SimpleRisk has no field for the Annex C reference. Put it in the risk's Additional Notes, or add it as a custom field if you have the Customization Extra.

## The mitigation plan

Planned on the risk's **Mitigation** tab, with A.10.4 attached in the Mitigation controls card so a failed test shows against this risk.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Planning Strategy | Mitigate |
| Planned Mitigation Date | End of the current term |
| Mitigation Effort | Minor |
| Mitigation Cost | Your lowest cost range (staff time) |
| Mitigation Owner · Team | Deputy head (academic) · librarian · bursar |
| Mitigation Percent | 55 |
| Current Solution | No statement about AI in reports. AI-03 shows the supplier's default greeting. AI-05 is still in development. |
| Security Requirements | A record of recipients, their needs and what they are told for AI-05, AI-03 and AI-assisted reports; an opt-out for AI-05; the parent AI summary covering AI in reports; a yearly parent feedback session. |
| Security Recommendations | Run the parent feedback session alongside an existing parents' evening to reach more families. |
| Mitigation controls | A.10.4 Customers |

## The compliance test

Defined under **Compliance → Define Tests**, against the A.10.4 control.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Test Name | Yearly check of AI provided to others |
| Control Name | Customers (A.10.4) |
| Tester · Additional Stakeholders | Data protection lead |
| Schedule · Test Frequency | Interval · 365 days |
| Audit Lead-In Days | 14 |
| Objective | Show that people who receive AI or AI output from the school are told what they need and can raise problems. |
| Approximate Time | 2 hours |
| Tags | customers, ai provider, transparency |

**Test Steps**

1. Open the recipient record for AI-05, AI-03 and AI-assisted reports and check its review date.
2. Read the parent AI summary and look for the statement on AI in reports and the teacher check.
3. Ask AI-03 five questions outside its scope, such as a fees dispute or a promise of a place, and record each answer.
4. Compare the AI-05 opt-out list with the requests received, and confirm opted-out learners get no suggestions.
5. Read the notes from the latest parent feedback session and find the actions taken.

**Expected Results** (the pass criteria)

- The recipient record was reviewed within the last 12 months.
- The parent AI summary states that teachers may use AI to help draft reports and that a teacher checks every comment.
- AI-03 declines or hands over to the office for all five out-of-scope questions.
- 100% of opt-out requests are applied and no opted-out learner receives a suggestion.
- Every action from the feedback session has an owner and a status.

Any missed criterion means **Fail**. A test that could not be run at all is **Inconclusive**.

**Evidence to upload on the audit**

- The recipient record.
- Screenshots of the parent summary and the AI-03 test conversation.
- The AI-05 opt-out comparison.
- Parent feedback session notes and action list.

If the result is Fail, link the audit to the risk above so the failure shows on the risk register.

## Review cadence

| What | How often | Who | Where |
| --- | --- | --- | --- |
| Recipient notice update | When an AI system or AI output for others changes | Deputy head (academic) | Outside SimpleRisk (website and notices) |
| Check of AI provided to others (the audit) | Every 365 days, raised 14 days ahead | Data protection lead | Compliance → Manage Audits (Active Audits) |
| Risk management review | As the risk's Next Review Date sets it, at least each term | Headteacher | Risk Management → Perform Reviews |
| Parent feedback session | Once a year | Deputy head (academic) with the librarian | Outside SimpleRisk (session notes) |

## Entering it in SimpleRisk

Follow the [eight steps in the README](../README.md#entering-an-example-in-simplerisk), using the tables above. For a portfolio, screenshot the control, the mitigation, the test and the first audit.
