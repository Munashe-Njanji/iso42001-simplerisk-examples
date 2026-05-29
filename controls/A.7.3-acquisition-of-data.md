# A.7.3 Acquisition of data

*ISO/IEC 42001:2023 Annex A · A.7 Data for AI systems · worked example in SimpleRisk Core · part of [the example set](../README.md)*

## Why this control

- **The recommender needs learner data from other systems.** The library reading recommender (AI-05) is trained on borrowing history from the library system and reading-age scores from English department tests, both collected for other reasons.
- **Children's data needs a lawful route in.** Under the Cyber and Data Protection Act [Chapter 12:07], consent for a child comes from a parent or guardian (s10 and s26), so the school must check how each dataset was obtained before it is reused.
- **Suppliers acquire data too.** The early-warning analytics (AI-01) and the marking assistant (AI-02) take marks, attendance and essays from school systems, so the school must agree exactly which fields leave and on what terms.

## The control

In plain words, A.7.3 asks the organisation to decide and record how it obtains the data its AI systems use, including where it comes from, what kind and how much, and on what terms. In SimpleRisk the control is entered under **Governance → Define Control Frameworks → Create Controls**.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Control Short Name | Acquisition of data |
| Control Long Name | Data for AI systems is obtained only through approved, recorded routes with a lawful basis |
| Control Number | A.7.3 |
| Control Description | Before any dataset is used to train, test or run an AI system, the Head of IT records its source, the fields taken, the volume, the lawful basis and any parent consent or notice, and the data protection lead approves it. For supplier systems the same record covers the fields the school sends to the supplier. |
| Supplemental Guidance | Use one data acquisition form per dataset and keep it in the AI system file. Take only the fields the system needs: for AI-05, borrowing history and reading-age score, not names, health or SEN fields. For AI-01, confirm in writing that no health or SEN fields are in the supplier feed. Refuse data from unofficial sources such as staff spreadsheets kept on personal drives. For supplier systems, A.7.3 applies through the field list agreed with the supplier. |
| Control Class · Phase · Family · Priority | Administrative · Map · Data for AI systems · Medium |
| Mapped Control Frameworks | ISO/IEC 42001:2023, mapped by Add Mapping |
| Mitigation Percent | 35 |

**AI systems this example touches:** [AI-01 Learner progress early-warning analytics](../ai-systems/README.md#ai-01), [AI-02 AI marking and feedback assistant](../ai-systems/README.md#ai-02), [AI-05 Library reading recommender](../ai-systems/README.md#ai-05)

**Related:** ISO/IEC 27001:2022 A.5.31; A.5.34 · NIST AI RMF MAP 4; GOVERN 6 · ISO/IEC 23894:2023 6.3.3 ([crosswalk](../docs/framework-crosswalk.md))

## The linked AI risk

Entered under **Risk Management → Submit Risk**, with Classic scoring.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Subject | Learner data is reused for AI without a recorded source or lawful basis |
| Category | AI data management |
| Site/Location | Main campus |
| Control Regulation · Control Number | ISO/IEC 42001:2023 · A.7.3 |
| Affected Assets | Library borrowing records, reading-age test scores, marks and attendance feeds, learner essays |
| Owner | Head of IT (the Owner's Manager is the headteacher) |
| Risk Source | Process |
| ISO/IEC 42001 Annex C reference | C.2.7 Privacy |
| Risk Scoring Method | Classic |
| Current Likelihood | Medium: the recommender project and two supplier systems all started by pulling data that was already to hand |
| Current Impact | Medium: a complaint or audit could force the school to delete the training data and rebuild the model, and parents may lose trust |
| Risk Assessment | Data collected for library loans and English tests is being reused to train AI-05, and marks and essays flow to suppliers for AI-01 and AI-02. If nobody records where each dataset came from and why its reuse is lawful, the school may process children's data without the parent notice the Cyber and Data Protection Act [Chapter 12:07] expects, send suppliers more fields than they need, and be unable to answer a parent who asks how their child's data got into a model. |

SimpleRisk has no field for the Annex C reference. Put it in the risk's Additional Notes, or add it as a custom field if you have the Customization Extra.

## The mitigation plan

Planned on the risk's **Mitigation** tab, with A.7.3 attached in the Mitigation controls card so a failed test shows against this risk.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Planning Strategy | Mitigate |
| Planned Mitigation Date | End of the current term |
| Mitigation Effort | Minor |
| Mitigation Cost | Your lowest cost range (staff time) |
| Mitigation Owner · Team | Head of IT · data protection lead |
| Mitigation Percent | 35 |
| Current Solution | The IT team exported two years of borrowing history to a shared folder for the recommender. No form or approval exists. Supplier feeds were set up by the suppliers during onboarding. |
| Security Requirements | A data acquisition form for each dataset; data protection lead approval before first use; a parent notice covering AI-05 training; a written field list for each supplier feed; a register of approved AI datasets. |
| Security Recommendations | Add the data acquisition form to the AI system impact assessment pack so new projects cannot skip it. |
| Mitigation controls | A.7.3 Acquisition of data |

## The compliance test

Defined under **Compliance → Define Tests**, against the A.7.3 control.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Test Name | Yearly data acquisition check |
| Control Name | Acquisition of data (A.7.3) |
| Tester · Additional Stakeholders | Data protection lead |
| Schedule · Test Frequency | Interval · 365 days |
| Audit Lead-In Days | 30 |
| Objective | Show that every dataset used by an AI system has an approved acquisition record and that supplier feeds carry only the agreed fields. |
| Approximate Time | 3 hours |
| Tags | data acquisition, ai data, privacy |

**Test Steps**

1. List every dataset in the AI data register and every data feed named in the AI system inventory.
2. For each one, open the data acquisition form and check the source, field list, lawful basis and approval date.
3. Search the shared drives and the IT team's working folders for AI training or test files that are not in the register.
4. Export one sample record from the AI-01 supplier feed and compare its fields with the agreed field list.
5. Check that the parent notice covering AI-05 is on the website and was sent to Form 1 and 2 parents.

**Expected Results** (the pass criteria)

- 100% of datasets and feeds in the inventory have an approved acquisition form.
- No AI training or test file is found outside the register.
- The AI-01 sample record holds no field outside the agreed list, and no health or SEN field.
- The parent notice is published and the send record covers all Form 1 and 2 families.

Any missed criterion means **Fail**. A test that could not be run at all is **Inconclusive**.

**Evidence to upload on the audit**

- The AI data register export, dated within the audit window.
- Completed acquisition forms with approval signatures.
- The redacted sample feed record and field comparison.
- The parent notice and its send log.

If the result is Fail, link the audit to the risk above so the failure shows on the risk register.

## Review cadence

| What | How often | Who | Where |
| --- | --- | --- | --- |
| Dataset approval | Before any new dataset or feed is used | Head of IT, approved by the data protection lead | Outside SimpleRisk (AI system file) |
| Data acquisition check (the audit) | Every 365 days, raised 30 days ahead | Data protection lead | Compliance → Manage Audits (Active Audits) |
| Risk management review | As the risk's Next Review Date sets it, at least each term | Headteacher | Risk Management → Perform Reviews |
| Parent notice | Each September for new Form 1 families | Data protection lead | Outside SimpleRisk (school website and parent mail) |

## Entering it in SimpleRisk

Follow the [eight steps in the README](../README.md#entering-an-example-in-simplerisk), using the tables above. For a portfolio, screenshot the control, the mitigation, the test and the first audit.
