# A.3.2 AI roles and responsibilities

*ISO/IEC 42001:2023 Annex A · A.3 Internal organization · worked example in SimpleRisk Core · part of [the example set](../README.md)*

## Why this control

- **Each AI system needs a named owner.** When the early-warning analytics flags a learner wrongly, someone must be clearly responsible for fixing the cause.
- **A small IT team cannot own everything.** With one or two IT staff, decisions on teaching use, data protection and learner welfare must sit with the right people, not default to IT.
- **Clear roles let the governing body hold people to account.** Governors can only ask the right questions if they know who answers for what.

## The control

In plain words, A.3.2 asks the organisation to define and allocate the roles and responsibilities needed to manage AI, in line with its own needs. In SimpleRisk the control is entered under **Governance → Define Control Frameworks → Create Controls**.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Control Short Name | AI roles and responsibilities |
| Control Long Name | Every AI responsibility is assigned to a named role and accepted in writing |
| Control Number | A.3.2 |
| Control Description | A responsibility matrix lists each AI management task (policy, impact assessment, system ownership, data protection, supplier checks, incident handling, monitoring) and names who is accountable, who does the work, who is consulted and who is informed. Each named role holder signs to accept it. |
| Supplemental Guidance | Use the roles the school already has. The deputy head (academic) is the AI governance lead; each system in the inventory has one owner; the data protection lead is always consulted on personal data. Add AI duties to job descriptions at the next review rather than creating new posts. |
| Control Class · Phase · Family · Priority | Administrative · Govern · Internal organization · High |
| Mapped Control Frameworks | ISO/IEC 42001:2023, mapped by Add Mapping |
| Mitigation Percent | 45 |

**AI systems this example touches:** [AI-01 Learner progress early-warning analytics](../ai-systems/README.md#ai-01), [AI-02 AI marking and feedback assistant](../ai-systems/README.md#ai-02), [AI-03 Website enquiry chatbot](../ai-systems/README.md#ai-03), [AI-04 Staff generative AI assistant](../ai-systems/README.md#ai-04), [AI-05 Library reading recommender](../ai-systems/README.md#ai-05), [AI-06 AI-writing indicator in the plagiarism checker](../ai-systems/README.md#ai-06)

**Related:** ISO/IEC 27001:2022 5.3; A.5.2 · NIST AI RMF GOVERN 2 · ISO/IEC 23894:2023 5.4.3 ([crosswalk](../docs/framework-crosswalk.md))

## The linked AI risk

Entered under **Risk Management → Submit Risk**, with Classic scoring.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Subject | Nobody is clearly answerable when an AI system causes a problem |
| Category | AI governance |
| Site/Location | Main campus |
| Control Regulation · Control Number | ISO/IEC 42001:2023 · A.3.2 |
| Affected Assets | All AI systems in the inventory, decisions about learners, the governing body's oversight |
| Owner | Headteacher (the Owner's Manager is the chair of the governing body) |
| Risk Source | People |
| ISO/IEC 42001 Annex C reference | C.2.1 Accountability |
| Risk Scoring Method | Classic |
| Current Likelihood | Medium: owners are named in the inventory but duties beyond ownership were never written down |
| Current Impact | High: an unowned problem, such as an unfair flag on a learner, can go uncorrected for a whole term |
| Risk Assessment | System owners appear in the inventory, but no one has written down who runs impact assessments, who checks suppliers or who reports AI incidents. In practice the Head of IT is asked about everything, including teaching and welfare questions outside the IT role, and tasks fall between people when that person is away. |

SimpleRisk has no field for the Annex C reference. Put it in the risk's Additional Notes, or add it as a custom field if you have the Customization Extra.

## The mitigation plan

Planned on the risk's **Mitigation** tab, with A.3.2 attached in the Mitigation controls card so a failed test shows against this risk.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Planning Strategy | Mitigate |
| Planned Mitigation Date | End of the current term |
| Mitigation Effort | Minor |
| Mitigation Cost | Your lowest cost range (staff time) |
| Mitigation Owner · Team | Headteacher · deputy head (academic) |
| Mitigation Percent | 45 |
| Current Solution | Owners listed per system. No responsibility matrix and no signed acceptance. |
| Security Requirements | A responsibility matrix covering every AI management task; one accountable role per task; signed acceptance by each role holder; AI duties added to job descriptions; a deputy named for each system owner. |
| Security Recommendations | Present the matrix to governors with the AI policy so they can see who to ask about each system. |
| Mitigation controls | A.3.2 AI roles and responsibilities |

## The compliance test

Defined under **Compliance → Define Tests**, against the A.3.2 control.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Test Name | AI roles and responsibilities check |
| Control Name | AI roles and responsibilities (A.3.2) |
| Tester · Additional Stakeholders | Bursar · data protection lead |
| Schedule · Test Frequency | Interval · 365 days |
| Audit Lead-In Days | 30 |
| Objective | Show that every AI management task has one accountable role, that role holders have accepted their duties and that they know them. |
| Approximate Time | 2 hours |
| Tags | ai roles, accountability, governance |

**Test Steps**

1. Open the responsibility matrix and count the tasks with exactly one accountable role.
2. Compare the system owners in the matrix with the AI system inventory and note any system without an owner or a deputy.
3. Check the signed acceptance records against the current holders of each named role.
4. Open the job descriptions of the deputy head (academic), Head of IT and data protection lead and check that their AI duties are included.
5. Ask three system owners to describe what they must do if their system produces a harmful output, and compare the answers with the matrix.

**Expected Results** (the pass criteria)

- 100% of tasks in the matrix have exactly one accountable role.
- Every system in the inventory has a named owner and a named deputy.
- Every current role holder has signed acceptance within the last 12 months or since taking the role.
- AI duties appear in all three job descriptions checked.
- All three owners describe their incident duty in line with the matrix.

Any missed criterion means **Fail**. A test that could not be run at all is **Inconclusive**.

**Evidence to upload on the audit**

- The responsibility matrix with its approval date.
- Signed acceptance records for each role holder.
- Job description extracts showing AI duties.
- Interview notes signed by the tester.

If the result is Fail, link the audit to the risk above so the failure shows on the risk register.

## Review cadence

| What | How often | Who | Where |
| --- | --- | --- | --- |
| Matrix review | Once a year, and when a role holder changes | Headteacher, with the AI working group | Governance (control) |
| Roles check (the audit) | Every 365 days, raised 30 days ahead | Bursar, with the data protection lead | Compliance → Manage Audits (Active Audits) |
| Risk management review | As the risk's Next Review Date sets it, at least each term | Chair of the governing body | Risk Management → Perform Reviews |
| Job description update | At appointment and at each job description review | Headteacher | Outside SimpleRisk (HR records) |

## Entering it in SimpleRisk

Follow the [eight steps in the README](../README.md#entering-an-example-in-simplerisk), using the tables above. For a portfolio, screenshot the control, the mitigation, the test and the first audit.
