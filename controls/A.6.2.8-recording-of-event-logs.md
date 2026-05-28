# A.6.2.8 AI system recording of event logs

*ISO/IEC 42001:2023 Annex A · A.6 AI system life cycle · worked example in SimpleRisk Core · part of [the example set](../README.md)*

## Why this control

- **A parent may challenge an AI-assisted decision.** Under section 14 of the Cyber and Data Protection Act [Chapter 12:07] families can ask for correction, and the school needs logs to show what the system output and what the teacher decided.
- **Logs show a human stayed in the loop.** Section 25 gives the right not to be subject to a decision based solely on automated processing; logs of AI-02 suggestions beside final marks show the teacher decided.
- **Incidents need a record.** If AI-03 leaks information or gives harmful advice, logs are how the school finds out what happened in time to notify POTRAZ within 24 hours under SI 155 of 2024.

## The control

In plain words, A.6.2.8 asks the organisation to decide at which stages of an AI system's life event logs should be kept, and to make sure logging is switched on at least while the system is in use. In SimpleRisk the control is entered under **Governance → Define Control Frameworks → Create Controls**.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Control Short Name | AI system recording of event logs |
| Control Long Name | Each AI system keeps event logs that show what it output, which version produced it and what people did with it |
| Control Number | A.6.2.8 |
| Control Description | For each AI system the owner sets what is logged, where and for how long: for example AI-01 flags with model version and who viewed them; AI-02 suggested band beside the final mark; AI-03 conversations for 30 days; AI-06 scores beside the outcome of any review; AI-05 model version for each set of suggestions. Logs are protected from change and reviewed when an incident or complaint arises. |
| Supplemental Guidance | Ask suppliers which logs their products keep and for how long, and switch on any logging that is off by default. Keep retention as short as the purpose allows, and longer only where a complaint or misconduct case is open. Limit log access to the system owner, the Head of IT and the data protection lead. |
| Control Class · Phase · Family · Priority | Technical · Measure · AI system life cycle · High |
| Mapped Control Frameworks | ISO/IEC 42001:2023, mapped by Add Mapping |
| Mitigation Percent | 40 |

**AI systems this example touches:** [AI-01 Learner progress early-warning analytics](../ai-systems/README.md#ai-01), [AI-02 AI marking and feedback assistant](../ai-systems/README.md#ai-02), [AI-03 Website enquiry chatbot](../ai-systems/README.md#ai-03), [AI-05 Library reading recommender](../ai-systems/README.md#ai-05), [AI-06 AI-writing indicator in the plagiarism checker](../ai-systems/README.md#ai-06)

**Related:** ISO/IEC 27001:2022 A.8.15 · NIST AI RMF MEASURE 3 · ISO/IEC 23894:2023 6.6; 6.7 ([crosswalk](../docs/framework-crosswalk.md))

## The linked AI risk

Entered under **Risk Management → Submit Risk**, with Classic scoring.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Subject | The school cannot reconstruct what an AI system output, or what a teacher did with it, when a decision is challenged |
| Category | AI accountability |
| Site/Location | Main campus |
| Control Regulation · Control Number | ISO/IEC 42001:2023 · A.6.2.8 |
| Affected Assets | AI system logs, learner marks, misconduct records, chatbot conversations |
| Owner | Head of IT (the Owner's Manager is the headteacher) |
| Risk Source | System |
| ISO/IEC 42001 Annex C reference | C.2.1 Accountability |
| Risk Scoring Method | Classic |
| Current Likelihood | Medium: some supplier logging is on by default, but retention periods are unknown and AI-05 logs nothing yet |
| Current Impact | High: without logs the school cannot defend a misconduct decision or show that a teacher, not the AI, set a mark, and may miss the 24-hour breach notice |
| Risk Assessment | A parent disputes a mark or a misconduct allegation and asks what part AI played. If AI-02 suggestions and AI-06 scores were not logged beside the teacher's decision, the school cannot show the decision was not based solely on automated processing. If AI-03 conversations have already been deleted, a complaint about a wrong answer cannot be checked. A security incident may go unnoticed for days. |

SimpleRisk has no field for the Annex C reference. Put it in the risk's Additional Notes, or add it as a custom field if you have the Customization Extra.

## The mitigation plan

Planned on the risk's **Mitigation** tab, with A.6.2.8 attached in the Mitigation controls card so a failed test shows against this risk.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Planning Strategy | Mitigate |
| Planned Mitigation Date | End of the current term |
| Mitigation Effort | Considerable |
| Mitigation Cost | A middle cost range (staff time and possible supplier log retention fees) |
| Mitigation Owner · Team | Head of IT · data protection lead |
| Mitigation Percent | 40 |
| Current Solution | AI-03 keeps chat text for 30 days. Other logging is whatever each supplier does by default and has not been checked. |
| Security Requirements | A logging register per system stating events, location, retention and access; supplier logging switched on and confirmed; AI-05 logging built in before release; logs protected from change; a records hold for open complaints and misconduct cases. |
| Security Recommendations | Run a test retrieval each term: pick one AI-02 script and one AI-06 score and try to pull the full log trail within a working day. |
| Mitigation controls | A.6.2.8 AI system recording of event logs |

## The compliance test

Defined under **Compliance → Define Tests**, against the A.6.2.8 control.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Test Name | AI event log check |
| Control Name | AI system recording of event logs (A.6.2.8) |
| Tester · Additional Stakeholders | Data protection lead · exams officer |
| Schedule · Test Frequency | Interval · 90 days |
| Audit Lead-In Days | 14 |
| Objective | Show that each AI system logs the agreed events, keeps them for the agreed time and that a log trail can be retrieved. |
| Approximate Time | 3 hours |
| Tags | ai logging, accountability |

**Test Steps**

1. Open the logging register and check each system in use or in pilot has an entry stating events, retention and access.
2. Pick one AI-02 script marked this term and retrieve the suggested band, the final mark, the teacher and the date.
3. Pick one AI-06 score from this term and retrieve the score, the version and the outcome of any review.
4. Check the oldest AI-03 conversation held and compare its date with the 30-day retention rule.
5. List the people with access to AI log data and compare the list with the register.

**Expected Results** (the pass criteria)

- Every system in use or in pilot has a complete logging register entry.
- The full AI-02 trail is retrieved within one working day.
- The full AI-06 trail, including the version, is retrieved within one working day.
- No AI-03 conversation older than 30 days is held, other than those under a records hold.
- Log access is limited to the roles in the register, with no extra accounts.

Any missed criterion means **Fail**. A test that could not be run at all is **Inconclusive**.

**Evidence to upload on the audit**

- The logging register with its last review date.
- The two retrieved log trails, with learner names removed.
- The access list export for AI log data.

If the result is Fail, link the audit to the risk above so the failure shows on the risk register.

## Review cadence

| What | How often | Who | Where |
| --- | --- | --- | --- |
| Logging register review | Once a year, and when a system is added or changed | Head of IT, with the data protection lead | Governance (control) |
| Event log check (the audit) | Every 90 days, raised 14 days ahead | Data protection lead, with the exams officer | Compliance → Manage Audits (Active Audits) |
| Risk management review | As the risk's Next Review Date sets it, at least each term | Headteacher | Risk Management → Perform Reviews |
| Log retrieval on complaint or incident | When a complaint, misconduct case or incident is raised | Data protection lead | Outside SimpleRisk (incident and complaint records) |

## Entering it in SimpleRisk

Follow the [eight steps in the README](../README.md#entering-an-example-in-simplerisk), using the tables above. For a portfolio, screenshot the control, the mitigation, the test and the first audit.
