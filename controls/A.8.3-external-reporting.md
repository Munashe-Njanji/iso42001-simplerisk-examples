# A.8.3 External reporting

*ISO/IEC 42001:2023 Annex A · A.8 Information for interested parties of AI systems · worked example in SimpleRisk Core · part of [the example set](../README.md)*

## Why this control

- **Families notice harms first.** A parent may see that their child keeps being flagged by AI-01, or was questioned over an AI-06 score, and needs a clear way to raise it.
- **The law gives them rights.** The Cyber and Data Protection Act [Chapter 12:07] lets data subjects object and ask for correction (s14) and not be subject to a decision based solely on automated processing (s25), so the school needs a route that catches those requests.
- **Reports show where AI goes wrong.** A log of concerns from outside tells the AI working group which systems cause harm in practice.

## The control

In plain words, A.8.3 asks the organisation to give interested parties a way to report adverse impacts of its AI systems. In SimpleRisk the control is entered under **Governance → Define Control Frameworks → Create Controls**.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Control Short Name | External reporting |
| Control Long Name | Parents, learners and the public can report AI harms through a published route with set response times |
| Control Number | A.8.3 |
| Control Description | The school publishes an AI concerns route (a web form, a monitored email address and the school office) for parents, learners and visitors. The data protection lead logs every report, acknowledges it within 3 school days, responds within 15 school days, and passes trends to the AI working group each term. |
| Supplemental Guidance | Link the route from the parent AI summary, the AI-03 chatbot and the learner AI-05 page. Let people report without knowing which system was involved. Treat a report that a learner was harmed by an AI-based decision as both a concern and a possible s14 or s25 request. Keep the log linked to the AI system inventory so trends can be seen per system. |
| Control Class · Phase · Family · Priority | Administrative · Govern · Information for interested parties of AI systems · Medium |
| Mapped Control Frameworks | ISO/IEC 42001:2023, mapped by Add Mapping |
| Mitigation Percent | 45 |

**AI systems this example touches:** [AI-01 Learner progress early-warning analytics](../ai-systems/README.md#ai-01), [AI-02 AI marking and feedback assistant](../ai-systems/README.md#ai-02), [AI-03 Website enquiry chatbot](../ai-systems/README.md#ai-03), [AI-05 Library reading recommender](../ai-systems/README.md#ai-05), [AI-06 AI-writing indicator in the plagiarism checker](../ai-systems/README.md#ai-06)

**Related:** ISO/IEC 27001:2022 A.5.5 · NIST AI RMF GOVERN 4; MANAGE 4 · ISO/IEC 23894:2023 6.7 ([crosswalk](../docs/framework-crosswalk.md))

## The linked AI risk

Entered under **Risk Management → Submit Risk**, with Classic scoring.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Subject | Families have no clear way to report harm from the school's AI, so problems stay hidden |
| Category | AI transparency |
| Site/Location | Main campus |
| Control Regulation · Control Number | ISO/IEC 42001:2023 · A.8.3 |
| Affected Assets | Parent and learner trust, AI-01 flags, AI-06 scores, AI-03 chat records, the complaints process |
| Owner | Data protection lead (the Owner's Manager is the headteacher) |
| Risk Source | Process |
| ISO/IEC 42001 Annex C reference | C.3.2 Lack of transparency and explainability |
| Risk Scoring Method | Classic |
| Current Likelihood | Medium: concerns now arrive through the general complaints process and are not marked as AI-related |
| Current Impact | High: an unheard concern about a misconduct allegation or a flag could become a formal complaint or a breach of data subject rights |
| Risk Assessment | Parents and learners can complain through the general complaints process, but nothing tells them AI may have played a part or how to raise it. Reports that do come in are not marked as AI-related, so the AI working group never sees them. The school may miss a pattern of unfair AI-06 scores, or fail to treat a parent's objection as a request under s14 or s25 of the Cyber and Data Protection Act [Chapter 12:07]. |

SimpleRisk has no field for the Annex C reference. Put it in the risk's Additional Notes, or add it as a custom field if you have the Customization Extra.

## The mitigation plan

Planned on the risk's **Mitigation** tab, with A.8.3 attached in the Mitigation controls card so a failed test shows against this risk.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Planning Strategy | Mitigate |
| Planned Mitigation Date | End of the current term |
| Mitigation Effort | Minor |
| Mitigation Cost | Your lowest cost range (staff time) |
| Mitigation Owner · Team | Data protection lead · bursar (website) |
| Mitigation Percent | 45 |
| Current Solution | General complaints policy only. AI-03 has a 'contact the office' button but no way to report a bad answer. |
| Security Requirements | A published AI concerns route; links from the parent summary, AI-03 and AI-05; an AI concerns log; acknowledgement within 3 school days and a response within 15; a termly trend report to the AI working group. |
| Security Recommendations | Add a 'report this answer' button to AI-03 if the supplier supports it. |
| Mitigation controls | A.8.3 External reporting |

## The compliance test

Defined under **Compliance → Define Tests**, against the A.8.3 control.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Test Name | Termly AI concerns route check |
| Control Name | External reporting (A.8.3) |
| Tester · Additional Stakeholders | Head of IT |
| Schedule · Test Frequency | Interval · 90 days |
| Audit Lead-In Days | 14 |
| Objective | Show that the AI concerns route works end to end and that reports are handled on time and passed to the AI working group. |
| Approximate Time | 1.5 hours |
| Tags | external reporting, concerns, data subject rights |

**Test Steps**

1. Submit a test concern through the web form and one through the email address, each marked as a test, and record the time.
2. Check that each test concern appears in the AI concerns log and receives an acknowledgement.
3. Open the AI concerns log for the term and calculate the response time for every real report.
4. Check that links to the route appear on the parent AI summary, in AI-03 and on the AI-05 page.
5. Open the latest AI working group minutes and confirm the termly trend report was discussed.

**Expected Results** (the pass criteria)

- Both test concerns are logged and acknowledged within 3 school days.
- At least 90% of real reports this term received a response within 15 school days.
- Links to the route appear in all three places.
- The trend report appears in the AI working group minutes for the term.

Any missed criterion means **Fail**. A test that could not be run at all is **Inconclusive**.

**Evidence to upload on the audit**

- The test submissions and their acknowledgements.
- The AI concerns log extract with response times.
- Screenshots of the three links.
- The AI working group minute reference.

If the result is Fail, link the audit to the risk above so the failure shows on the risk register.

## Review cadence

| What | How often | Who | Where |
| --- | --- | --- | --- |
| Concern handling | As reports arrive | Data protection lead | Outside SimpleRisk (AI concerns log) |
| Concerns route check (the audit) | Every 90 days, raised 14 days ahead | Head of IT | Compliance → Manage Audits (Active Audits) |
| Risk management review | As the risk's Next Review Date sets it, at least each term | Headteacher | Risk Management → Perform Reviews |
| Trend report | Each term | Data protection lead, to the AI working group | Outside SimpleRisk (AI working group minutes) |

## Entering it in SimpleRisk

Follow the [eight steps in the README](../README.md#entering-an-example-in-simplerisk), using the tables above. For a portfolio, screenshot the control, the mitigation, the test and the first audit.
