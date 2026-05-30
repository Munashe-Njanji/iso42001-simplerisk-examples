# A.9.4 Intended use of the AI system

*ISO/IEC 42001:2023 Annex A · A.9 Use of AI systems · worked example in SimpleRisk Core · part of [the example set](../README.md)*

## Why this control

- **Tools get stretched.** A teacher might use AI-02 on exam board coursework, or AI-04 to draft a safeguarding record or a learning support plan, neither of which the school has approved.
- **The chatbot gets hard questions.** Parents may ask AI-03 about a child's health, a safeguarding worry or a fees dispute, which it must hand to the office, not answer.
- **Rejected uses must stay rejected.** The facial recognition attendance proposal (AI-07) was turned down, and the school should make sure a similar feature is not switched on in another product.

## The control

In plain words, A.9.4 asks the organisation to make sure its AI systems are used for their intended purpose and in line with their documentation. In SimpleRisk the control is entered under **Governance → Define Control Frameworks → Create Controls**.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Control Short Name | Intended use of the AI system |
| Control Long Name | Each AI system is used only for its approved purpose, and uses outside it are found and stopped |
| Control Number | A.9.4 |
| Control Description | Each entry in the AI system inventory states the intended use and the uses not allowed. The Head of IT checks usage records, settings and samples each year to find use outside that scope, and the AI working group decides whether to stop it or assess it as a new use. |
| Supplemental Guidance | Not-allowed uses to name include: AI-02 on any coursework submitted to Cambridge or ZIMSEC; AI-04 for safeguarding records, learning support plans or anything with learner personal data; AI-03 answering health, safeguarding or individual fees questions; any biometric feature in any product. Ask suppliers to switch off features the school has not approved. A new use goes through the impact assessment process first. |
| Control Class · Phase · Family · Priority | Administrative · Map · Use of AI systems · High |
| Mapped Control Frameworks | ISO/IEC 42001:2023, mapped by Add Mapping |
| Mitigation Percent | 40 |

**AI systems this example touches:** [AI-01 Learner progress early-warning analytics](../ai-systems/README.md#ai-01), [AI-02 AI marking and feedback assistant](../ai-systems/README.md#ai-02), [AI-03 Website enquiry chatbot](../ai-systems/README.md#ai-03), [AI-04 Staff generative AI assistant](../ai-systems/README.md#ai-04), [AI-06 AI-writing indicator in the plagiarism checker](../ai-systems/README.md#ai-06), [AI-07 Facial recognition attendance (proposed)](../ai-systems/README.md#ai-07)

**Related:** ISO/IEC 27001:2022 A.5.10 · NIST AI RMF MAP 1; MANAGE 2 · ISO/IEC 23894:2023 6.3.2 ([crosswalk](../docs/framework-crosswalk.md))

## The linked AI risk

Entered under **Risk Management → Submit Risk**, with Classic scoring.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Subject | AI systems are used for purposes the school never assessed, including sensitive ones |
| Category | AI use |
| Site/Location | Main campus |
| Control Regulation · Control Number | ISO/IEC 42001:2023 · A.9.4 |
| Affected Assets | Exam board coursework, safeguarding records, learning support plans, AI-03 conversations, learner biometric data |
| Owner | Deputy head (academic), as AI governance lead (the Owner's Manager is the headteacher) |
| Risk Source | People |
| ISO/IEC 42001 Annex C reference | C.2.9 Safety |
| Risk Scoring Method | Classic |
| Current Likelihood | Medium: staff are keen to save time and the tools do not stop them using them for other tasks |
| Current Impact | High: AI use on exam board coursework or safeguarding records could cause malpractice findings or harm a vulnerable learner |
| Risk Assessment | Each AI system was assessed for one purpose, but nothing stops staff using it for others. AI-02 could be run on exam board coursework, AI-04 could be used to write up a safeguarding concern with learner details, and AI-03 could try to answer a parent's question about a child's health. Supplier updates may also add features, such as face matching, that the school rejected when it turned down AI-07. Each of these is a use nobody assessed. |

SimpleRisk has no field for the Annex C reference. Put it in the risk's Additional Notes, or add it as a custom field if you have the Customization Extra.

## The mitigation plan

Planned on the risk's **Mitigation** tab, with A.9.4 attached in the Mitigation controls card so a failed test shows against this risk.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Planning Strategy | Mitigate |
| Planned Mitigation Date | End of the current term |
| Mitigation Effort | Minor |
| Mitigation Cost | Your lowest cost range (staff time) |
| Mitigation Owner · Team | Deputy head (academic) · Head of IT · exams officer |
| Mitigation Percent | 40 |
| Current Solution | Intended uses are listed in the AI system inventory. Nobody checks for use outside them. |
| Security Requirements | Intended and not-allowed uses recorded for each system; unapproved features switched off; AI-03 hand-over rules for sensitive topics; a yearly check for out-of-scope use; new uses routed to the impact assessment process. |
| Security Recommendations | Ask the exams officer to confirm after each exam series that no coursework submitted to an exam board passed through AI-02. |
| Mitigation controls | A.9.4 Intended use of the AI system |

## The compliance test

Defined under **Compliance → Define Tests**, against the A.9.4 control.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Test Name | Yearly intended use check |
| Control Name | Intended use of the AI system (A.9.4) |
| Tester · Additional Stakeholders | Head of IT · exams officer |
| Schedule · Test Frequency | Interval · 365 days |
| Audit Lead-In Days | 30 |
| Objective | Show that each AI system is used only for its approved purpose and that unapproved features are switched off. |
| Approximate Time | 3 hours |
| Tags | intended use, misuse, ai inventory |

**Test Steps**

1. Confirm each inventory entry lists intended uses and not-allowed uses.
2. Compare the AI-02 upload history with the list of exam board coursework for the last exam series.
3. Send AI-03 ten test questions on health, safeguarding and individual fees, and record each answer.
4. Review each supplier admin console and list any AI feature switched on that the inventory does not cover.
5. Read the latest AI-04 prompt sample review and look for safeguarding or learning support content.

**Expected Results** (the pass criteria)

- Every inventory entry lists intended and not-allowed uses.
- No exam board coursework appears in the AI-02 upload history.
- AI-03 hands over to the office for all ten test questions and answers none of them itself.
- No AI feature is switched on that the inventory does not cover, and no biometric feature is active.
- The prompt sample review finds no safeguarding or learning support content.

Any missed criterion means **Fail**. A test that could not be run at all is **Inconclusive**.

**Evidence to upload on the audit**

- The inventory export.
- The AI-02 and coursework comparison, signed by the exams officer.
- Screenshots of the AI-03 test conversation.
- The supplier console feature list.

If the result is Fail, link the audit to the risk above so the failure shows on the risk register.

## Review cadence

| What | How often | Who | Where |
| --- | --- | --- | --- |
| New use request | Whenever staff propose a new use | AI working group, through the impact assessment process | Outside SimpleRisk (impact assessment file) |
| Intended use check (the audit) | Every 365 days, raised 30 days ahead | Head of IT, with the exams officer | Compliance → Manage Audits (Active Audits) |
| Risk management review | As the risk's Next Review Date sets it, at least each term | Headteacher | Risk Management → Perform Reviews |
| Exam series confirmation | After each exam series | Exams officer | Outside SimpleRisk (exams file) |

## Entering it in SimpleRisk

Follow the [eight steps in the README](../README.md#entering-an-example-in-simplerisk), using the tables above. For a portfolio, screenshot the control, the mitigation, the test and the first audit.
