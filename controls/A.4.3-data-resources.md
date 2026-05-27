# A.4.3 Data resources

*ISO/IEC 42001:2023 Annex A · A.4 Resources for AI systems · worked example in SimpleRisk Core · part of [the example set](../README.md)*

## Why this control

- **AI is only as sound as its data.** The reading recommender learns from borrowing history; if Form 1 borrowing was lost during a library move, its suggestions for that group will be weak.
- **Learner data carries legal duties.** Each data set used by an AI system must have a lawful basis, a retention period and, for children, consent through a parent or guardian where that is the basis.
- **Knowing what goes in limits what can go wrong.** A record that says no health or SEN fields feed the early-warning analytics lets the school prove it.

## The control

In plain words, A.4.3 asks the organisation to record information about the data resources used by its AI systems, such as where the data came from, its quality, how it is prepared and how long it is kept. In SimpleRisk the control is entered under **Governance → Define Control Frameworks → Create Controls**.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Control Short Name | Data resources |
| Control Long Name | Each data set used by an AI system is documented with its source, purpose, quality and retention |
| Control Number | A.4.3 |
| Control Description | A data resource register lists every data set used to train, run or test an AI system: its source, the fields used, the lawful basis, whether it contains learner data, known quality limits, how it was prepared (for example pseudonymised), who can access it and how long it is kept. The data protection lead approves each entry. |
| Supplemental Guidance | For supplier systems, record the school data sent to the supplier and ask the supplier for a summary of the data their model was trained on. For AI-05, record the training, validation and test sets separately, with their date ranges and the pseudonymisation method. List the fields that are deliberately excluded. |
| Control Class · Phase · Family · Priority | Technical · Map · Resources for AI systems · High |
| Mapped Control Frameworks | ISO/IEC 42001:2023, mapped by Add Mapping |
| Mitigation Percent | 35 |

**AI systems this example touches:** [AI-01 Learner progress early-warning analytics](../ai-systems/README.md#ai-01), [AI-02 AI marking and feedback assistant](../ai-systems/README.md#ai-02), [AI-05 Library reading recommender](../ai-systems/README.md#ai-05), [AI-06 AI-writing indicator in the plagiarism checker](../ai-systems/README.md#ai-06)

**Related:** ISO/IEC 27001:2022 A.5.9; A.5.12 · NIST AI RMF MAP 2 · ISO/IEC 23894:2023 5.4.4 ([crosswalk](../docs/framework-crosswalk.md))

## The linked AI risk

Entered under **Risk Management → Submit Risk**, with Classic scoring.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Subject | Learner data feeds AI systems without a clear record of what, why and for how long |
| Category | AI data |
| Site/Location | Main campus |
| Control Regulation · Control Number | ISO/IEC 42001:2023 · A.4.3 |
| Affected Assets | Marks, attendance and homework data; borrowing history and reading-age scores; submitted assignments; learner essays |
| Owner | Data protection lead (the Owner's Manager is the headteacher) |
| Risk Source | System |
| ISO/IEC 42001 Annex C reference | C.2.3 Availability and quality of training and test data |
| Risk Scoring Method | Classic |
| Current Likelihood | Medium: data flows to suppliers were set up by the suppliers and never fully mapped |
| Current Impact | High: undocumented learner data can breach the Cyber and Data Protection Act [Chapter 12:07] and lead to biased outputs that no one can trace |
| Risk Assessment | The school cannot say exactly which fields the student information system sends to the early-warning model, or how long the marking assistant's supplier keeps essays. The recommender's training set has a gap for one term when the library system was replaced. Without a register, the school cannot answer a parent's access request fully or show that sensitive data under s11 is kept out. |

SimpleRisk has no field for the Annex C reference. Put it in the risk's Additional Notes, or add it as a custom field if you have the Customization Extra.

## The mitigation plan

Planned on the risk's **Mitigation** tab, with A.4.3 attached in the Mitigation controls card so a failed test shows against this risk.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Planning Strategy | Mitigate |
| Planned Mitigation Date | End of the current term |
| Mitigation Effort | Considerable |
| Mitigation Cost | Your lowest cost range (staff time) |
| Mitigation Owner · Team | Data protection lead · Head of IT |
| Mitigation Percent | 35 |
| Current Solution | Data flows partly known. No register. The recommender's training data is documented in the developer's notes only. |
| Security Requirements | A data resource register covering every AI data set; fields used and fields excluded; lawful basis and, for children's data relying on consent, parent or guardian consent under s10 and s26; known quality limits; retention period; data protection lead approval; supplier confirmation of data sent and kept. |
| Security Recommendations | Run a field-by-field export check on the student information system feed to AI-01 once, so the register starts from fact rather than the supplier's description. |
| Mitigation controls | A.4.3 Data resources |

## The compliance test

Defined under **Compliance → Define Tests**, against the A.4.3 control.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Test Name | AI data resource register check |
| Control Name | Data resources (A.4.3) |
| Tester · Additional Stakeholders | Head of IT · data protection lead |
| Schedule · Test Frequency | Interval · 90 days |
| Audit Lead-In Days | 14 |
| Objective | Show that every data set used by an AI system is registered, approved and matches what is actually sent or used. |
| Approximate Time | 3 hours |
| Tags | ai data, data protection, register |

**Test Steps**

1. List the data sets in the register and compare them with the data fields in each system's resource record.
2. Export one sample record from the feed to AI-01 and compare its fields with the register entry, noting any field not listed.
3. For AI-05, check that the training, validation and test sets are each recorded with date ranges and the pseudonymisation method.
4. Check each entry for a lawful basis, retention period and data protection lead approval date.
5. Ask each supplier system owner for the supplier's latest written confirmation of data received and retention, and check it is under 12 months old.

**Expected Results** (the pass criteria)

- Every data set named in a resource record has a register entry.
- The AI-01 feed contains no field missing from the register and no health or SEN field.
- All three AI-05 data sets are recorded with date ranges and method.
- 100% of entries have a lawful basis, retention period and approval date.
- Every supplier system has a written data confirmation dated within 12 months.

Any missed criterion means **Fail**. A test that could not be run at all is **Inconclusive**.

**Evidence to upload on the audit**

- The data resource register, exported within the audit window.
- The AI-01 sample export with personal values masked.
- Supplier data confirmations.

If the result is Fail, link the audit to the risk above so the failure shows on the risk register.

## Review cadence

| What | How often | Who | Where |
| --- | --- | --- | --- |
| Register update | Before any new data set is used, and on any change | Data protection lead | Governance (control) document and the data register |
| Register check (the audit) | Every 90 days, raised 14 days ahead | Head of IT, with the data protection lead | Compliance → Manage Audits (Active Audits) |
| Supplier data confirmation | Once a year and at contract renewal | System owner, with the bursar | Outside SimpleRisk (supplier file) |
| Risk management review | As the risk's Next Review Date sets it, at least each term | Headteacher | Risk Management → Perform Reviews |

## Entering it in SimpleRisk

Follow the [eight steps in the README](../README.md#entering-an-example-in-simplerisk), using the tables above. For a portfolio, screenshot the control, the mitigation, the test and the first audit.
