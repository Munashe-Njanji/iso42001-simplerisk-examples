# A.7.6 Data preparation

*ISO/IEC 42001:2023 Annex A · A.7 Data for AI systems · worked example in SimpleRisk Core · part of [the example set](../README.md)*

## Why this control

- **Names slip into uploaded essays.** The marking assistant (AI-02) should only receive essays with names removed, but teachers prepare them by hand and a name in a header or file name is easy to miss.
- **Pseudonymisation must hold.** AI-05 training data uses learner IDs in place of names. If the key sits beside the data, the protection is lost.
- **Preparation choices shape results.** How the IT team handles gaps, groups reading ages and splits training from test data changes what the recommender suggests, so the steps must be written and repeatable.

## The control

In plain words, A.7.6 asks the organisation to define and record the methods it uses to prepare data for its AI systems, and the criteria for choosing them. In SimpleRisk the control is entered under **Governance → Define Control Frameworks → Create Controls**.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Control Short Name | Data preparation |
| Control Long Name | Data is prepared for AI systems by written, repeatable methods that protect learner identity |
| Control Number | A.7.6 |
| Control Description | The Head of IT documents each preparation step for AI-05 (cleaning, pseudonymisation, grouping, train and test split) and runs it by script. Teachers in the AI-02 pilot follow a written checklist to remove names and identifiers before upload, and a sample is checked each term. |
| Supplemental Guidance | For AI-05, keep the pseudonymisation key in a separate restricted folder that only the Head of IT can open, and split training and test data by learner so the same learner never appears in both. For AI-02, use the platform export option that strips names where one exists, and check file names, headers and footers. Record why each method was chosen, for example why missing scores are left out rather than estimated. |
| Control Class · Phase · Family · Priority | Technical · Measure · Data for AI systems · Medium |
| Mapped Control Frameworks | ISO/IEC 42001:2023, mapped by Add Mapping |
| Mitigation Percent | 35 |

**AI systems this example touches:** [AI-02 AI marking and feedback assistant](../ai-systems/README.md#ai-02), [AI-05 Library reading recommender](../ai-systems/README.md#ai-05)

**Related:** ISO/IEC 27001:2022 A.8.11 · NIST AI RMF MAP 2; MEASURE 2 · ISO/IEC 23894:2023 6.4.3 ([crosswalk](../docs/framework-crosswalk.md))

## The linked AI risk

Entered under **Risk Management → Submit Risk**, with Classic scoring.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Subject | Poorly prepared data exposes learner identity or skews AI results |
| Category | AI data management |
| Site/Location | Main campus |
| Control Regulation · Control Number | ISO/IEC 42001:2023 · A.7.6 |
| Affected Assets | Learner essays sent to AI-02, AI-05 training and test sets, the pseudonymisation key |
| Owner | Head of IT (the Owner's Manager is the headteacher) |
| Risk Source | People |
| ISO/IEC 42001 Annex C reference | C.3.4 Risk sources related to machine learning |
| Risk Scoring Method | Classic |
| Current Likelihood | High: name removal for AI-02 is done by hand by several teachers under time pressure |
| Current Impact | Medium: a named essay reaching a supplier is a privacy breach, and a leaky test split overstates AI-05 accuracy |
| Risk Assessment | In the AI-02 pilot, teachers remove names from essays by hand before upload. A missed name in a file name or footer sends identifiable learner work to a supplier. For AI-05, preparation was done in a spreadsheet with no written steps, the pseudonymisation key is stored beside the data, and the same learners may appear in training and test data, so the model looks more accurate than it is. |

SimpleRisk has no field for the Annex C reference. Put it in the risk's Additional Notes, or add it as a custom field if you have the Customization Extra.

## The mitigation plan

Planned on the risk's **Mitigation** tab, with A.7.6 attached in the Mitigation controls card so a failed test shows against this risk.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Planning Strategy | Mitigate |
| Planned Mitigation Date | End of the current term |
| Mitigation Effort | Minor |
| Mitigation Cost | Your lowest cost range (staff time) |
| Mitigation Owner · Team | Head of IT · heads of department (pilot departments) |
| Mitigation Percent | 35 |
| Current Solution | No written preparation method. AI-02 teachers were told in a meeting to delete names. AI-05 data was cleaned by hand in a spreadsheet. |
| Security Requirements | A written preparation procedure and script for AI-05; the pseudonymisation key stored apart with restricted access; a learner-level train and test split; a name-removal checklist for AI-02 users; a termly sample check of uploaded essays. |
| Security Recommendations | Ask the AI-02 supplier whether the tool can reject uploads that contain names from the class list. |
| Mitigation controls | A.7.6 Data preparation |

## The compliance test

Defined under **Compliance → Define Tests**, against the A.7.6 control.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Test Name | Termly data preparation check |
| Control Name | Data preparation (A.7.6) |
| Tester · Additional Stakeholders | Data protection lead |
| Schedule · Test Frequency | Interval · 90 days |
| Audit Lead-In Days | 14 |
| Objective | Show that AI-02 uploads carry no learner names and that AI-05 data is prepared by the written method with the key held apart. |
| Approximate Time | 2 hours |
| Tags | data preparation, pseudonymisation, ai data |

**Test Steps**

1. Pull a random sample of 30 essays uploaded to AI-02 this term from the upload history.
2. Check each essay's file name, header, footer and body for learner names or exam candidate numbers.
3. Open the AI-05 preparation script and compare its steps with the written procedure.
4. Check the access list on the folder holding the pseudonymisation key.
5. Run the overlap query to count learner IDs that appear in both the AI-05 training and test sets.

**Expected Results** (the pass criteria)

- None of the 30 sampled essays contains a learner name or candidate number.
- Every step in the written procedure is in the script, and the script does nothing the procedure leaves out.
- Only the Head of IT has access to the key folder, and it is separate from the data folder.
- The overlap query returns zero learner IDs.

Any missed criterion means **Fail**. A test that could not be run at all is **Inconclusive**.

**Evidence to upload on the audit**

- The essay sample worksheet signed by the tester.
- The script and procedure comparison.
- A screenshot of the key folder access list.
- The overlap query output.

If the result is Fail, link the audit to the risk above so the failure shows on the risk register.

## Review cadence

| What | How often | Who | Where |
| --- | --- | --- | --- |
| Preparation procedure review | Once a year, or when a preparation step changes | Head of IT | Governance (control) |
| Data preparation check (the audit) | Every 90 days, raised 14 days ahead | Data protection lead | Compliance → Manage Audits (Active Audits) |
| Risk management review | As the risk's Next Review Date sets it, at least each term | Headteacher | Risk Management → Perform Reviews |
| Name-removal checklist | Each time essays are uploaded to AI-02 | Pilot teachers | Outside SimpleRisk (department workflow) |

## Entering it in SimpleRisk

Follow the [eight steps in the README](../README.md#entering-an-example-in-simplerisk), using the tables above. For a portfolio, screenshot the control, the mitigation, the test and the first audit.
