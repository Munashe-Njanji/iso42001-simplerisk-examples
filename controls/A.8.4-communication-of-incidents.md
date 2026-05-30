# A.8.4 Communication of incidents

*ISO/IEC 42001:2023 Annex A · A.8 Information for interested parties of AI systems · worked example in SimpleRisk Core · part of [the example set](../README.md)*

## Why this control

- **A chatbot can be wrong in public.** If the enquiry chatbot (AI-03) gives a wrong fees deadline or admissions date, parents act on it, and the school must correct it quickly and to the right people.
- **AI incidents can be data breaches.** A supplier breach exposing essays from AI-02 or marks from AI-01 triggers the duty under SI 155 of 2024 to notify POTRAZ within 24 hours.
- **Silence damages trust.** Staff, parents and governors should hear about an AI incident from the school, in plain words, with what is being done about it.

## The control

In plain words, A.8.4 asks the organisation to plan how it will tell users and other interested parties about incidents involving its AI systems. In SimpleRisk the control is entered under **Governance → Define Control Frameworks → Create Controls**.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Control Short Name | Communication of incidents |
| Control Long Name | An AI incident communication plan says who is told, by whom and how fast |
| Control Number | A.8.4 |
| Control Description | The Head of IT and the data protection lead keep an AI incident communication plan that sets incident levels, who must be told at each level (staff, learners, parents, governors, POTRAZ, exam boards, suppliers), who approves messages, and the time limits, including notice to POTRAZ within 24 hours of a personal data breach. The plan is tested once a year. |
| Supplemental Guidance | Build on the existing data breach procedure. Add AI-specific triggers: wrong answers from AI-03 about fees or admissions, a supplier model change that alters AI-06 scores, a fault in AI-01 that flags one group unfairly. Prepare template messages for parents and staff. The headteacher approves anything sent to all parents. |
| Control Class · Phase · Family · Priority | Administrative · Manage · Information for interested parties of AI systems · High |
| Mapped Control Frameworks | ISO/IEC 42001:2023, mapped by Add Mapping |
| Mitigation Percent | 40 |

**AI systems this example touches:** [AI-01 Learner progress early-warning analytics](../ai-systems/README.md#ai-01), [AI-02 AI marking and feedback assistant](../ai-systems/README.md#ai-02), [AI-03 Website enquiry chatbot](../ai-systems/README.md#ai-03), [AI-04 Staff generative AI assistant](../ai-systems/README.md#ai-04), [AI-05 Library reading recommender](../ai-systems/README.md#ai-05), [AI-06 AI-writing indicator in the plagiarism checker](../ai-systems/README.md#ai-06)

**Related:** ISO/IEC 27001:2022 A.5.24; A.5.26; A.6.8 · NIST AI RMF MANAGE 4 · ISO/IEC 23894:2023 6.2 ([crosswalk](../docs/framework-crosswalk.md))

## The linked AI risk

Entered under **Risk Management → Submit Risk**, with Classic scoring.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Subject | An AI incident is handled quietly or late, and affected families are not told |
| Category | AI incident management |
| Site/Location | Main campus |
| Control Regulation · Control Number | ISO/IEC 42001:2023 · A.8.4 |
| Affected Assets | Learner records held by AI suppliers, AI-03 public answers, the school's reputation, its standing with POTRAZ |
| Owner | Head of IT (the Owner's Manager is the headteacher) |
| Risk Source | System |
| ISO/IEC 42001 Annex C reference | C.2.10 Security |
| Risk Scoring Method | Classic |
| Current Likelihood | Low: no serious AI incident has happened yet, and most systems are advisory |
| Current Impact | Very High: a late or missing breach notice under SI 155 of 2024, or parents acting on wrong information, would bring regulatory and reputational harm |
| Risk Assessment | The school has a data breach procedure but nothing for AI incidents that are not breaches, such as the chatbot giving wrong fees deadlines or a supplier update changing AI-writing scores. When a breach does involve an AI supplier, it is not clear who notifies POTRAZ within the 24 hours SI 155 of 2024 requires, or who tells parents. A slow or muddled response would harm families and the school's standing as a licensed data controller. |

SimpleRisk has no field for the Annex C reference. Put it in the risk's Additional Notes, or add it as a custom field if you have the Customization Extra.

## The mitigation plan

Planned on the risk's **Mitigation** tab, with A.8.4 attached in the Mitigation controls card so a failed test shows against this risk.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Planning Strategy | Mitigate |
| Planned Mitigation Date | End of the current term |
| Mitigation Effort | Minor |
| Mitigation Cost | Your lowest cost range (staff time) |
| Mitigation Owner · Team | Head of IT · data protection lead · headteacher |
| Mitigation Percent | 40 |
| Current Solution | A data breach procedure from last year. It does not mention AI systems or suppliers. |
| Security Requirements | An AI incident communication plan with levels and contact lists; template messages; supplier contacts and their own notice duties; a yearly tabletop exercise; an incident log entry for every AI incident. |
| Security Recommendations | Ask each AI supplier to name the person who will contact the school within 12 hours of an incident, so the 24-hour POTRAZ limit can be met. |
| Mitigation controls | A.8.4 Communication of incidents |

## The compliance test

Defined under **Compliance → Define Tests**, against the A.8.4 control.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Test Name | Yearly AI incident communication exercise |
| Control Name | Communication of incidents (A.8.4) |
| Tester · Additional Stakeholders | Data protection lead |
| Schedule · Test Frequency | Interval · 365 days |
| Audit Lead-In Days | 30 |
| Objective | Show that the plan is current and that the school can tell the right people within the set times. |
| Approximate Time | 3 hours |
| Tags | incident communication, breach notice, ai incidents |

**Test Steps**

1. Open the AI incident communication plan and check the version date, approver and contact list.
2. Run a tabletop exercise with the headteacher, Head of IT and bursar using a scenario of an AI supplier breach exposing learner essays.
3. Time how long the group takes to agree the incident level and draft the POTRAZ notice and the parent message.
4. Call or email the incident contact at two AI suppliers and confirm the details in the plan are correct.
5. Review the AI incident log for the year and check each incident was communicated as the plan required.

**Expected Results** (the pass criteria)

- The plan was reviewed within the last 12 months and every named contact is current.
- The draft POTRAZ notice is ready within 4 hours of the start of the exercise.
- The parent message is drafted and approved by the headteacher during the exercise.
- Both supplier contacts respond and match the plan.
- Every logged AI incident shows the messages sent and when.

Any missed criterion means **Fail**. A test that could not be run at all is **Inconclusive**.

**Evidence to upload on the audit**

- The current plan with its approval.
- Exercise notes with timings, signed by the tester.
- The drafted POTRAZ notice and parent message.
- The AI incident log extract.

If the result is Fail, link the audit to the risk above so the failure shows on the risk register.

## Review cadence

| What | How often | Who | Where |
| --- | --- | --- | --- |
| Incident communication | When an AI incident occurs | Head of IT and data protection lead, approved by the headteacher | Outside SimpleRisk (incident log and school messaging) |
| Incident communication exercise (the audit) | Every 365 days, raised 30 days ahead | Data protection lead | Compliance → Manage Audits (Active Audits) |
| Risk management review | As the risk's Next Review Date sets it, at least each term | Headteacher | Risk Management → Perform Reviews |
| Plan update | After each incident or exercise | Head of IT | Governance (control) |

## Entering it in SimpleRisk

Follow the [eight steps in the README](../README.md#entering-an-example-in-simplerisk), using the tables above. For a portfolio, screenshot the control, the mitigation, the test and the first audit.
