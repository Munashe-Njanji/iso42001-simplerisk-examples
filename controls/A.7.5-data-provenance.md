# A.7.5 Data provenance

*ISO/IEC 42001:2023 Annex A · A.7 Data for AI systems · worked example in SimpleRisk Core · part of [the example set](../README.md)*

## Why this control

- **The school must be able to rebuild the recommender.** If AI-05 behaves oddly, the IT team needs to know exactly which data version and which steps produced the model in use.
- **A deletion request needs a trail.** If a parent asks for their child's data to be removed, the school must find every dataset and model version it reached.
- **Supplier models have a history too.** The school cannot see how the marking assistant (AI-02) or the AI-writing indicator (AI-06) were trained, so it should ask suppliers for a provenance statement and keep it.

## The control

In plain words, A.7.5 asks the organisation to define and keep a record of where its AI data came from and what happened to it across the data and system life cycle. In SimpleRisk the control is entered under **Governance → Define Control Frameworks → Create Controls**.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Control Short Name | Data provenance |
| Control Long Name | Each AI dataset has a provenance record showing its origin, versions and changes |
| Control Number | A.7.5 |
| Control Description | The Head of IT keeps a provenance record for every AI-05 dataset (origin system, extract date, version, each transformation and which model versions used it) and files a provenance statement from each AI supplier describing the origin of its training data. |
| Supplemental Guidance | A simple versioned log is enough: dataset name, version number, extract date, source, script or step applied, who did it, and the model version trained on it. Store extracts read-only with a checksum. For supplier systems, ask at contract renewal what data the model was trained on, whether school data is used for training, and how changes are announced. |
| Control Class · Phase · Family · Priority | Technical · Map · Data for AI systems · Low |
| Mapped Control Frameworks | ISO/IEC 42001:2023, mapped by Add Mapping |
| Mitigation Percent | 40 |

**AI systems this example touches:** [AI-01 Learner progress early-warning analytics](../ai-systems/README.md#ai-01), [AI-02 AI marking and feedback assistant](../ai-systems/README.md#ai-02), [AI-05 Library reading recommender](../ai-systems/README.md#ai-05), [AI-06 AI-writing indicator in the plagiarism checker](../ai-systems/README.md#ai-06)

**Related:** ISO/IEC 27001:2022 A.5.12; A.5.33 · NIST AI RMF MAP 4; GOVERN 6 · ISO/IEC 23894:2023 6.7 ([crosswalk](../docs/framework-crosswalk.md))

## The linked AI risk

Entered under **Risk Management → Submit Risk**, with Classic scoring.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Subject | The school cannot trace which data built an AI model or where a learner's data went |
| Category | AI data management |
| Site/Location | Main campus |
| Control Regulation · Control Number | ISO/IEC 42001:2023 · A.7.5 |
| Affected Assets | AI-05 training and test sets, AI-05 model versions, supplier provenance statements |
| Owner | Head of IT (the Owner's Manager is the headteacher) |
| Risk Source | Process |
| ISO/IEC 42001 Annex C reference | C.3.6 System life cycle issues |
| Risk Scoring Method | Classic |
| Current Likelihood | Medium: the recommender data has been extracted three times by hand with no version log |
| Current Impact | Low: AI-05 only makes book suggestions, though a deletion request could still not be fully met |
| Risk Assessment | AI-05 training data has been pulled and reworked several times by the IT team with no record of which version trained which model. If the model gives poor suggestions or a parent asks for their child's data to be removed, the school cannot show where the data went. For supplier systems the school holds no statement of where the training data came from, so it cannot judge likely bias or answer a parent's question about it. |

SimpleRisk has no field for the Annex C reference. Put it in the risk's Additional Notes, or add it as a custom field if you have the Customization Extra.

## The mitigation plan

Planned on the risk's **Mitigation** tab, with A.7.5 attached in the Mitigation controls card so a failed test shows against this risk.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Planning Strategy | Mitigate |
| Planned Mitigation Date | End of the current term |
| Mitigation Effort | Minor |
| Mitigation Cost | Your lowest cost range (staff time) |
| Mitigation Owner · Team | Head of IT |
| Mitigation Percent | 40 |
| Current Solution | Three CSV extracts of borrowing history sit in a shared folder with dates in the file names. No log links them to model versions. No supplier has been asked about training data. |
| Security Requirements | A provenance log for AI-05 datasets and model versions; read-only storage with checksums; provenance statements for AI-01, AI-02, AI-03, AI-04 and AI-06 filed in each supplier record. |
| Security Recommendations | Write the provenance log entry from the extract script itself so it cannot be skipped. |
| Mitigation controls | A.7.5 Data provenance |

## The compliance test

Defined under **Compliance → Define Tests**, against the A.7.5 control.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Test Name | Yearly data provenance check |
| Control Name | Data provenance (A.7.5) |
| Tester · Additional Stakeholders | Data protection lead |
| Schedule · Test Frequency | Interval · 365 days |
| Audit Lead-In Days | 30 |
| Objective | Show that AI-05 data and models can be traced end to end and that supplier provenance statements are on file. |
| Approximate Time | 2 hours |
| Tags | data provenance, ai data, traceability |

**Test Steps**

1. Open the AI-05 model version in use and find its training dataset version in the provenance log.
2. Recalculate the checksum of that dataset file and compare it with the logged value.
3. Pick one pseudonymised learner ID and trace it through every dataset version and model version in the log.
4. Check the supplier record for each supplier AI system in use and confirm a provenance statement is filed.
5. Compare the transformation steps in the log with the preparation scripts in the AI-05 code repository.

**Expected Results** (the pass criteria)

- The model in use links to exactly one logged dataset version.
- The recalculated checksum matches the logged value.
- The sampled learner ID can be traced to every dataset and model version that holds it.
- Provenance statements are filed for all five supplier AI systems in use, or a dated request is on file for any missing.
- Every logged transformation has a matching script or written procedure.

Any missed criterion means **Fail**. A test that could not be run at all is **Inconclusive**.

**Evidence to upload on the audit**

- The provenance log extract.
- The checksum comparison output.
- The learner trace worksheet signed by the tester.
- Supplier provenance statements or dated request emails.

If the result is Fail, link the audit to the risk above so the failure shows on the risk register.

## Review cadence

| What | How often | Who | Where |
| --- | --- | --- | --- |
| Provenance log entry | Each time an AI-05 dataset is extracted or changed | Head of IT | Outside SimpleRisk (AI-05 project repository) |
| Provenance check (the audit) | Every 365 days, raised 30 days ahead | Data protection lead | Compliance → Manage Audits (Active Audits) |
| Risk management review | As the risk's Next Review Date sets it, at least each term | Headteacher | Risk Management → Perform Reviews |
| Supplier provenance statement | At contract start and renewal | Bursar with the Head of IT | Outside SimpleRisk (supplier record) |

## Entering it in SimpleRisk

Follow the [eight steps in the README](../README.md#entering-an-example-in-simplerisk), using the tables above. For a portfolio, screenshot the control, the mitigation, the test and the first audit.
