# A.8.5 Information for interested parties

*ISO/IEC 42001:2023 Annex A · A.8 Information for interested parties of AI systems · worked example in SimpleRisk Core · part of [the example set](../README.md)*

## Why this control

- **Several bodies expect information.** Exam boards set rules on AI in coursework, POTRAZ licenses the school as a data controller under SI 155 of 2024, and governors need regular AI updates.
- **Duties are easy to miss.** Each comes from a different place on a different timetable, so a single register stops one slipping.
- **The exams officer needs a clear line.** The marking assistant (AI-02) must stay out of exam board coursework, and the school may be asked to confirm how it handles AI-written work.

## The control

In plain words, A.8.5 asks the organisation to work out and record what information about its AI systems it must give to interested parties, and then to give it. In SimpleRisk the control is entered under **Governance → Define Control Frameworks → Create Controls**.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Control Short Name | Information for interested parties |
| Control Long Name | A register lists every duty to inform outside parties about AI and shows each is met |
| Control Number | A.8.5 |
| Control Description | The data protection lead keeps a register of information duties about AI: to exam boards (through the exams officer), to POTRAZ under SI 155 of 2024, to the governing body, to parents and to suppliers. Each entry records what is due, when, who provides it, and when it was last sent. |
| Supplemental Guidance | Start from the interested parties in the AI management system scope. Include exam board declarations and malpractice rules on AI-generated work, data controller licence updates where AI processing changes, termly AI reports to governors and the yearly parent AI summary. Review the register when a new system is adopted or a body changes its rules. |
| Control Class · Phase · Family · Priority | Administrative · Govern · Information for interested parties of AI systems · Medium |
| Mapped Control Frameworks | ISO/IEC 42001:2023, mapped by Add Mapping |
| Mitigation Percent | 50 |

**AI systems this example touches:** [AI-01 Learner progress early-warning analytics](../ai-systems/README.md#ai-01), [AI-02 AI marking and feedback assistant](../ai-systems/README.md#ai-02), [AI-03 Website enquiry chatbot](../ai-systems/README.md#ai-03), [AI-04 Staff generative AI assistant](../ai-systems/README.md#ai-04), [AI-06 AI-writing indicator in the plagiarism checker](../ai-systems/README.md#ai-06)

**Related:** ISO/IEC 27001:2022 7.4; A.5.5 · NIST AI RMF GOVERN 5 · ISO/IEC 23894:2023 6.2 ([crosswalk](../docs/framework-crosswalk.md))

## The linked AI risk

Entered under **Risk Management → Submit Risk**, with Classic scoring.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Subject | The school misses a duty to inform an exam board, regulator or governors about its AI use |
| Category | AI governance |
| Site/Location | Main campus |
| Control Regulation · Control Number | ISO/IEC 42001:2023 · A.8.5 |
| Affected Assets | Exam board centre standing, data controller licence, governor oversight, parent AI summary |
| Owner | Data protection lead (the Owner's Manager is the headteacher) |
| Risk Source | External |
| ISO/IEC 42001 Annex C reference | C.2.1 Accountability |
| Risk Scoring Method | Classic |
| Current Likelihood | Low: most duties are already met informally by the exams officer and the headteacher |
| Current Impact | High: a missed exam board duty about AI-generated coursework could lead to malpractice findings against learners |
| Risk Assessment | Exam boards, POTRAZ, governors and parents each expect different information about the school's AI use. These duties are spread across the exams officer, the bursar and the headteacher with no single list. If a body changes its rules on AI in coursework, or a new AI system changes the school's data processing, the change may not be passed on, and learners or the school could pay for it. |

SimpleRisk has no field for the Annex C reference. Put it in the risk's Additional Notes, or add it as a custom field if you have the Customization Extra.

## The mitigation plan

Planned on the risk's **Mitigation** tab, with A.8.5 attached in the Mitigation controls card so a failed test shows against this risk.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Planning Strategy | Mitigate |
| Planned Mitigation Date | End of the current term |
| Mitigation Effort | Trivial |
| Mitigation Cost | Your lowest cost range (staff time) |
| Mitigation Owner · Team | Data protection lead · exams officer |
| Mitigation Percent | 50 |
| Current Solution | The exams officer follows exam board notices. Governors received one AI update last year. No register. |
| Security Requirements | A register of AI information duties; a named provider for each; the date each was last met; a yearly review; a check each time a system is added to the inventory. |
| Security Recommendations | Add exam board AI notices to the exams officer's standing item at senior leadership meetings. |
| Mitigation controls | A.8.5 Information for interested parties |

## The compliance test

Defined under **Compliance → Define Tests**, against the A.8.5 control.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Test Name | Yearly AI information duties check |
| Control Name | Information for interested parties (A.8.5) |
| Tester · Additional Stakeholders | Head of IT |
| Schedule · Test Frequency | Interval · 365 days |
| Audit Lead-In Days | 30 |
| Objective | Show that every duty to inform an outside party about AI is in the register and was met on time. |
| Approximate Time | 2 hours |
| Tags | interested parties, reporting duties, exams |

**Test Steps**

1. Open the register and check the date of its last review.
2. List the current exam board notices on AI in coursework and confirm each is in the register.
3. For each register entry due in the last 12 months, find the evidence that it was met and note the date.
4. Compare the AI system inventory with the register and list any system added since the last review.
5. Check the governors' minutes for termly AI reports.

**Expected Results** (the pass criteria)

- The register was reviewed within the last 12 months.
- Every current exam board AI notice is in the register.
- At least 95% of duties due in the period were met by their due date.
- Every system added to the inventory since the last review has been checked against the register.
- Governors received an AI report in each of the last three terms.

Any missed criterion means **Fail**. A test that could not be run at all is **Inconclusive**.

**Evidence to upload on the audit**

- The register export.
- Sent items or receipts for each duty met.
- The tester's comparison of the register and the inventory.
- The governors' minute references.

If the result is Fail, link the audit to the risk above so the failure shows on the risk register.

## Review cadence

| What | How often | Who | Where |
| --- | --- | --- | --- |
| Information duty | As each register entry falls due | The provider named in the register | Outside SimpleRisk (AI information duties register) |
| Information duties check (the audit) | Every 365 days, raised 30 days ahead | Head of IT | Compliance → Manage Audits (Active Audits) |
| Risk management review | As the risk's Next Review Date sets it, at least each term | Headteacher | Risk Management → Perform Reviews |
| Register review | Once a year, and when a system is adopted | Data protection lead with the exams officer | Governance (control) |

## Entering it in SimpleRisk

Follow the [eight steps in the README](../README.md#entering-an-example-in-simplerisk), using the tables above. For a portfolio, screenshot the control, the mitigation, the test and the first audit.
