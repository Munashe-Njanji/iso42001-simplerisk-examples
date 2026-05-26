# A.3.3 Reporting of concerns

*ISO/IEC 42001:2023 Annex A · A.3 Internal organization · worked example in SimpleRisk Core · part of [the example set](../README.md)*

## Why this control

- **The people closest to AI see problems first.** A teacher may notice the marking assistant scoring one group of learners lower long before any report shows it.
- **Learners and parents need a way in too.** A learner wrongly suspected of using AI must know how to raise it without fear of making things worse.
- **A concern that has no route is lost.** Without a channel, worries are shared in the staffroom and never reach the AI governance lead.

## The control

In plain words, A.3.3 asks the organisation to set up a way for people to report concerns about its role with AI systems throughout their life cycle. In SimpleRisk the control is entered under **Governance → Define Control Frameworks → Create Controls**.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Control Short Name | Reporting of concerns |
| Control Long Name | Staff, learners and parents can raise AI concerns through a known, protected route |
| Control Number | A.3.3 |
| Control Description | An AI concern form and a named contact (the deputy head (academic)) let anyone raise a concern about an AI system, confidentially if they wish. Concerns are logged, acknowledged within 5 school days, investigated and closed with a reply. Anyone raising a concern in good faith is protected from any detriment. |
| Supplemental Guidance | Link the route to the existing whistleblowing and complaints procedures rather than building a separate one. Allow a concern to be raised about the person who would normally receive it, by routing it to the headteacher. Tell learners about it in assemblies and parents in the newsletter. |
| Control Class · Phase · Family · Priority | Administrative · Govern · Internal organization · High |
| Mapped Control Frameworks | ISO/IEC 42001:2023, mapped by Add Mapping |
| Mitigation Percent | 25 |

**AI systems this example touches:** [AI-01 Learner progress early-warning analytics](../ai-systems/README.md#ai-01), [AI-02 AI marking and feedback assistant](../ai-systems/README.md#ai-02), [AI-03 Website enquiry chatbot](../ai-systems/README.md#ai-03), [AI-04 Staff generative AI assistant](../ai-systems/README.md#ai-04), [AI-06 AI-writing indicator in the plagiarism checker](../ai-systems/README.md#ai-06)

**Related:** ISO/IEC 27001:2022 A.6.8 · NIST AI RMF GOVERN 4; MEASURE 3 · ISO/IEC 23894:2023 6.2 ([crosswalk](../docs/framework-crosswalk.md))

## The linked AI risk

Entered under **Risk Management → Submit Risk**, with Classic scoring.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Subject | Concerns about AI harm to learners go unreported or unanswered |
| Category | AI safety and welfare |
| Site/Location | Main campus |
| Control Regulation · Control Number | ISO/IEC 42001:2023 · A.3.3 |
| Affected Assets | Learner welfare, fairness of marks and misconduct decisions, staff confidence, the school's reputation |
| Owner | Deputy head (academic), as AI governance lead (the Owner's Manager is the headteacher) |
| Risk Source | People |
| ISO/IEC 42001 Annex C reference | C.2.9 Safety |
| Risk Scoring Method | Classic |
| Current Likelihood | High: there is no AI-specific route and two informal complaints about the AI-writing indicator were handled by email with no record |
| Current Impact | High: an unheard concern can leave a learner wrongly accused of misconduct or a biased tool in use for months |
| Risk Assessment | Concerns about AI currently reach whoever the person happens to ask. Two parents complained last term that the AI-writing score was used against their children; neither complaint was logged or linked to the system owner. Under the Cyber and Data Protection Act [Chapter 12:07] s14, learners and parents also have a right to object and seek correction, which the school must be able to receive and act on. |

SimpleRisk has no field for the Annex C reference. Put it in the risk's Additional Notes, or add it as a custom field if you have the Customization Extra.

## The mitigation plan

Planned on the risk's **Mitigation** tab, with A.3.3 attached in the Mitigation controls card so a failed test shows against this risk.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Planning Strategy | Mitigate |
| Planned Mitigation Date | End of the current term |
| Mitigation Effort | Minor |
| Mitigation Cost | Your lowest cost range (staff time) |
| Mitigation Owner · Team | Deputy head (academic) · data protection lead |
| Mitigation Percent | 25 |
| Current Solution | No AI concern route. Complaints go through the general complaints procedure or by email to individual staff. |
| Security Requirements | An AI concern form open to staff, learners and parents; a concern log; acknowledgement within 5 school days; a confidential option and a route around the usual recipient; protection from detriment written into the procedure; termly reporting of themes to the AI working group. |
| Security Recommendations | Run a short assembly for Forms 3 to 6 on how to raise a concern about the AI-writing indicator, since they are the learners most affected. |
| Mitigation controls | A.3.3 Reporting of concerns |

## The compliance test

Defined under **Compliance → Define Tests**, against the A.3.3 control.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Test Name | AI concern route check |
| Control Name | Reporting of concerns (A.3.3) |
| Tester · Additional Stakeholders | Data protection lead · learning support lead |
| Schedule · Test Frequency | Interval · 90 days |
| Audit Lead-In Days | 14 |
| Objective | Show that the concern route is known and working, and that every concern is acknowledged, investigated and closed. |
| Approximate Time | 2 hours |
| Tags | ai concerns, reporting, welfare |

**Test Steps**

1. Open the concern log and list every AI concern received in the last 90 days with its received, acknowledged and closed dates.
2. Submit a test concern through the form and record how long it takes to be acknowledged.
3. Check the general complaints log for the same period and note any complaint that mentions an AI system but was not copied to the concern log.
4. Open the closed concerns and check each has a reply to the person who raised it and a note of any action on the system.
5. Ask five learners in Forms 3 to 6 and five staff how they would raise a concern about an AI tool.

**Expected Results** (the pass criteria)

- 100% of concerns in the period were acknowledged within 5 school days, including the test concern.
- No AI-related complaint in the general complaints log is missing from the concern log.
- Every closed concern has a reply and a recorded action or reason for no action.
- At least 8 of the 10 learners and staff asked can describe the route correctly.

Any missed criterion means **Fail**. A test that could not be run at all is **Inconclusive**.

**Evidence to upload on the audit**

- The concern log, exported within the audit window.
- The test concern record with its acknowledgement time.
- Interview notes signed by the tester.

If the result is Fail, link the audit to the risk above so the failure shows on the risk register.

## Review cadence

| What | How often | Who | Where |
| --- | --- | --- | --- |
| Concern handling | Each concern, acknowledged within 5 school days | Deputy head (academic) | Outside SimpleRisk (concern log) |
| Route check (the audit) | Every 90 days, raised 14 days ahead | Data protection lead, with the learning support lead | Compliance → Manage Audits (Active Audits) |
| Themes report | Each term | Deputy head (academic) to the AI working group | Governance (control) and the working group minutes |
| Risk management review | As the risk's Next Review Date sets it, at least each term | Headteacher | Risk Management → Perform Reviews |

## Entering it in SimpleRisk

Follow the [eight steps in the README](../README.md#entering-an-example-in-simplerisk), using the tables above. For a portfolio, screenshot the control, the mitigation, the test and the first audit.
