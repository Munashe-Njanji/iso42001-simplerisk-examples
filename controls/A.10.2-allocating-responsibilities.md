# A.10.2 Allocating responsibilities

*ISO/IEC 42001:2023 Annex A · A.10 Third-party and customer relationships · worked example in SimpleRisk Core · part of [the example set](../README.md)*

## Why this control

- **Most of the school's AI belongs to someone else.** Five of its AI systems come from suppliers, so who does what (monitoring, fixing errors, handling data requests) must be agreed.
- **Gaps appear between parties.** If a parent objects to an AI-01 flag, it must be clear whether the school or the supplier corrects the data and the model.
- **Accountability stays with the school.** As data controller under the Cyber and Data Protection Act [Chapter 12:07], the school answers to parents and POTRAZ even when a supplier processes the data.

## The control

In plain words, A.10.2 asks the organisation to make sure responsibilities across the AI system life cycle are shared out between it and its partners, suppliers, customers and other third parties. In SimpleRisk the control is entered under **Governance → Define Control Frameworks → Create Controls**.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Control Short Name | Allocating responsibilities |
| Control Long Name | A responsibility matrix for each AI system shows who does what across its life cycle |
| Control Number | A.10.2 |
| Control Description | For each supplier AI system, the Head of IT and the bursar agree a responsibility matrix with the supplier covering configuration, data input, model updates, monitoring, incident handling, data subject requests, retention and deletion. The matrix is attached to the contract and reviewed each year. |
| Supplemental Guidance | Use a simple table with life cycle stages down the side and the school, the supplier and any sub-processor across the top. Mark who is responsible and who must be told. Pay attention to s14 requests (objection and correction) and to model changes. AI-05 needs a matrix too, showing the split between the IT team, the librarian and English teachers. |
| Control Class · Phase · Family · Priority | Administrative · Govern · Third-party and customer relationships · Medium |
| Mapped Control Frameworks | ISO/IEC 42001:2023, mapped by Add Mapping |
| Mitigation Percent | 50 |

**AI systems this example touches:** [AI-01 Learner progress early-warning analytics](../ai-systems/README.md#ai-01), [AI-02 AI marking and feedback assistant](../ai-systems/README.md#ai-02), [AI-03 Website enquiry chatbot](../ai-systems/README.md#ai-03), [AI-04 Staff generative AI assistant](../ai-systems/README.md#ai-04), [AI-05 Library reading recommender](../ai-systems/README.md#ai-05), [AI-06 AI-writing indicator in the plagiarism checker](../ai-systems/README.md#ai-06)

**Related:** ISO/IEC 27001:2022 A.5.2; A.5.19; A.5.20 · NIST AI RMF GOVERN 6 · ISO/IEC 23894:2023 5.4.3 ([crosswalk](../docs/framework-crosswalk.md))

## The linked AI risk

Entered under **Risk Management → Submit Risk**, with Classic scoring.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Subject | Nobody owns a task that falls between the school and an AI supplier |
| Category | Third-party AI |
| Site/Location | Main campus |
| Control Regulation · Control Number | ISO/IEC 42001:2023 · A.10.2 |
| Affected Assets | Supplier contracts, learner data held by suppliers, AI-01, AI-02, AI-03, AI-04 and AI-06 settings |
| Owner | Head of IT (the Owner's Manager is the bursar) |
| Risk Source | External |
| ISO/IEC 42001 Annex C reference | C.3.1 Complexity of environment |
| Risk Scoring Method | Classic |
| Current Likelihood | Medium: contracts were signed on supplier terms that say little about who monitors the AI or handles data requests |
| Current Impact | Medium: a data request or model fault could go unhandled for weeks, though no system makes final decisions |
| Risk Assessment | The school relies on five supplier AI systems, some with sub-processors the school has never seen named. The contracts are the suppliers' standard terms and do not say who monitors model performance, who corrects data after an objection, or who tells whom about a model change. When something goes wrong each side may assume the other is dealing with it, while the school still answers to parents and the regulator as data controller. |

SimpleRisk has no field for the Annex C reference. Put it in the risk's Additional Notes, or add it as a custom field if you have the Customization Extra.

## The mitigation plan

Planned on the risk's **Mitigation** tab, with A.10.2 attached in the Mitigation controls card so a failed test shows against this risk.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Planning Strategy | Mitigate |
| Planned Mitigation Date | End of the current term |
| Mitigation Effort | Considerable |
| Mitigation Cost | Your lowest cost range (staff time and supplier meetings) |
| Mitigation Owner · Team | Head of IT · bursar |
| Mitigation Percent | 50 |
| Current Solution | Supplier standard terms. No responsibility matrix. Sub-processors not listed for three suppliers. |
| Security Requirements | A responsibility matrix for each AI system; sub-processors listed; the matrix attached to the contract or order; a yearly review with each supplier; an internal matrix for AI-05. |
| Security Recommendations | Start with AI-01 and AI-06, the two high-risk systems in daily use. |
| Mitigation controls | A.10.2 Allocating responsibilities |

## The compliance test

Defined under **Compliance → Define Tests**, against the A.10.2 control.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Test Name | Yearly responsibility allocation check |
| Control Name | Allocating responsibilities (A.10.2) |
| Tester · Additional Stakeholders | Data protection lead |
| Schedule · Test Frequency | Interval · 365 days |
| Audit Lead-In Days | 30 |
| Objective | Show that every AI system has an agreed responsibility matrix and that tasks are carried out by the party it names. |
| Approximate Time | 3 hours |
| Tags | third party, responsibilities, raci |

**Test Steps**

1. List the AI systems in use and confirm a responsibility matrix is on file for each.
2. Check that each supplier matrix is signed or acknowledged by the supplier and names any sub-processors.
3. Pick two data subject requests or objections from the last year and trace which party handled each step.
4. Pick one supplier model update from the last year and check the notice went to the party the matrix names.
5. Check the review date on each matrix.

**Expected Results** (the pass criteria)

- Every AI system in use has a responsibility matrix.
- Every supplier matrix is acknowledged by the supplier and lists its sub-processors.
- Both traced requests were handled by the parties the matrix names.
- The model update notice reached the named party.
- Every matrix was reviewed within the last 12 months.

Any missed criterion means **Fail**. A test that could not be run at all is **Inconclusive**.

**Evidence to upload on the audit**

- The responsibility matrices.
- Supplier acknowledgements.
- The request and update trace notes signed by the tester.

If the result is Fail, link the audit to the risk above so the failure shows on the risk register.

## Review cadence

| What | How often | Who | Where |
| --- | --- | --- | --- |
| Matrix agreement | At contract start and renewal | Head of IT with the bursar and the supplier | Outside SimpleRisk (contract file) |
| Responsibility check (the audit) | Every 365 days, raised 30 days ahead | Data protection lead | Compliance → Manage Audits (Active Audits) |
| Risk management review | As the risk's Next Review Date sets it, at least each term | Bursar | Risk Management → Perform Reviews |
| Matrix review | Once a year with each supplier | Head of IT | Governance (control) |

## Entering it in SimpleRisk

Follow the [eight steps in the README](../README.md#entering-an-example-in-simplerisk), using the tables above. For a portfolio, screenshot the control, the mitigation, the test and the first audit.
