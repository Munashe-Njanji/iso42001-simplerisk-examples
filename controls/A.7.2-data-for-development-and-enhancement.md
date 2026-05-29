# A.7.2 Data for development and enhancement of AI system

*ISO/IEC 42001:2023 Annex A · A.7 Data for AI systems · worked example in SimpleRisk Core · part of [the example set](../README.md)*

## Why this control

- **AI-05 is trained on children's reading records.** Borrowing history and reading-age scores belong to learners in Forms 1 and 2, so the school must manage that data carefully from the start.
- **Supplier tools can learn from school data.** The marking assistant (AI-02) and the staff generative AI assistant (AI-04) must not use learner essays or staff prompts to improve their products unless the school has agreed.
- **Parents' consent rules apply to children.** Sections 10 and 26 of the Cyber and Data Protection Act [Chapter 12:07] require consent through a parent or guardian, which shapes what data the school may use and how.

## The control

In plain words, A.7.2 asks the organisation to define, record and follow data management processes for the data used to develop and improve its AI systems. In SimpleRisk the control is entered under **Governance → Define Control Frameworks → Create Controls**.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Control Short Name | Data for development and enhancement of AI system |
| Control Long Name | Data used to build or improve AI systems is managed under a documented process with privacy, consent and supplier limits |
| Control Number | A.7.2 |
| Control Description | A data management procedure for AI development sets which data may be used, the lawful basis and parental consent position, pseudonymisation before training, storage and access, retention and deletion, and the rules for supplier use of school data. The data protection lead approves each AI-05 training extract. |
| Supplemental Guidance | Use the least data that works: AI-05 needs borrowing history and reading age, not names, classes or SEN status. Pseudonymise before the data leaves the library system. Check supplier settings for AI-02 and AI-04 each term to confirm training on school data stays off. Delete training extracts once the model is accepted, keeping only what is needed to rebuild it. |
| Control Class · Phase · Family · Priority | Administrative · Map · Data for AI systems · High |
| Mapped Control Frameworks | ISO/IEC 42001:2023, mapped by Add Mapping |
| Mitigation Percent | 50 |

**AI systems this example touches:** [AI-05 Library reading recommender](../ai-systems/README.md#ai-05), [AI-02 AI marking and feedback assistant](../ai-systems/README.md#ai-02), [AI-04 Staff generative AI assistant](../ai-systems/README.md#ai-04)

**Related:** ISO/IEC 27001:2022 A.5.12; A.8.33 · NIST AI RMF MAP 2; MEASURE 2 · ISO/IEC 23894:2023 6.4.2 ([crosswalk](../docs/framework-crosswalk.md))

## The linked AI risk

Entered under **Risk Management → Submit Risk**, with Classic scoring.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Subject | Children's data is used to build or improve AI systems without proper limits, consent or deletion |
| Category | AI data management |
| Site/Location | Main campus |
| Control Regulation · Control Number | ISO/IEC 42001:2023 · A.7.2 |
| Affected Assets | Borrowing history and reading-age scores, AI-05 training extracts, learner essays in AI-02, staff prompts in AI-04 |
| Owner | Data protection lead (the Owner's Manager is the headteacher) |
| Risk Source | People |
| ISO/IEC 42001 Annex C reference | C.2.7 Privacy |
| Risk Scoring Method | Classic |
| Current Likelihood | Medium: AI-05 extracts are pseudonymised, but extracts are copied to the developer's laptop and supplier settings have changed after updates before |
| Current Impact | High: misuse of children's data breaks the parent consent rules and could need a breach notice to POTRAZ within 24 hours under SI 155 of 2024 |
| Risk Assessment | Training extracts for AI-05 may keep more fields than needed, stay on a laptop long after training, or be combined with other records so learners can be identified. A supplier update could turn on training with customer data for AI-02, so learner essays help build a commercial product. The school would then be using children's data beyond what parents agreed to. |

SimpleRisk has no field for the Annex C reference. Put it in the risk's Additional Notes, or add it as a custom field if you have the Customization Extra.

## The mitigation plan

Planned on the risk's **Mitigation** tab, with A.7.2 attached in the Mitigation controls card so a failed test shows against this risk.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Planning Strategy | Mitigate |
| Planned Mitigation Date | End of the current term |
| Mitigation Effort | Minor |
| Mitigation Cost | Your lowest cost range (staff time) |
| Mitigation Owner · Team | Data protection lead · Head of IT |
| Mitigation Percent | 50 |
| Current Solution | AI-05 extracts are pseudonymised by the Head of IT. Training with customer data was switched off for AI-04 at purchase. AI-02 settings have not been checked. |
| Security Requirements | A data management procedure for AI development; a data protection lead approval for each AI-05 training extract; a field list showing why each field is needed; storage on school systems only; a retention and deletion rule; a termly check of supplier training settings; the parent consent position recorded. |
| Security Recommendations | Store AI-05 training extracts on the school's file server in an access-controlled folder, not on personal or portable devices. |
| Mitigation controls | A.7.2 Data for development and enhancement of AI system |

## The compliance test

Defined under **Compliance → Define Tests**, against the A.7.2 control.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Test Name | AI development data check |
| Control Name | Data for development and enhancement of AI system (A.7.2) |
| Tester · Additional Stakeholders | Head of IT · learning support lead |
| Schedule · Test Frequency | Interval · 90 days |
| Audit Lead-In Days | 14 |
| Objective | Show that data used to build or improve AI systems was approved, limited, protected and deleted on time, and that suppliers do not train on school data. |
| Approximate Time | 2 hours |
| Tags | ai data, privacy |

**Test Steps**

1. List every AI-05 training extract made in the last 90 days and check each has a dated data protection lead approval.
2. Open the latest extract and compare its fields with the approved field list.
3. Search the latest extract for names, admission numbers and SEN fields.
4. Check the storage location of all extracts and confirm any extract past its retention date has been deleted.
5. Log in to the AI-02 and AI-04 admin settings and record whether training with customer data is switched off.

**Expected Results** (the pass criteria)

- 100% of extracts in the period have a dated approval made before the extract was used.
- The latest extract contains no fields beyond the approved list.
- No names, admission numbers or SEN fields are found.
- All extracts are on the school file server, and none is held past its retention date.
- Training with customer data is switched off in both AI-02 and AI-04.

Any missed criterion means **Fail**. A test that could not be run at all is **Inconclusive**.

**Evidence to upload on the audit**

- The extract approvals with dates.
- The field comparison and search results for the latest extract.
- Screenshots of the AI-02 and AI-04 training settings, dated within the audit window.

If the result is Fail, link the audit to the risk above so the failure shows on the risk register.

## Review cadence

| What | How often | Who | Where |
| --- | --- | --- | --- |
| Training extract approval | Before each AI-05 training extract is made | Data protection lead | Outside SimpleRisk (data protection records) |
| Development data check (the audit) | Every 90 days, raised 14 days ahead | Head of IT, with the learning support lead | Compliance → Manage Audits (Active Audits) |
| Risk management review | As the risk's Next Review Date sets it, at least each term | Headteacher | Risk Management → Perform Reviews |
| Procedure review | Once a year, or when a new data source is proposed | AI working group | Governance (control) and the working group minutes |

## Entering it in SimpleRisk

Follow the [eight steps in the README](../README.md#entering-an-example-in-simplerisk), using the tables above. For a portfolio, screenshot the control, the mitigation, the test and the first audit.
