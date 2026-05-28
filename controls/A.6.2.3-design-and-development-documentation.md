# A.6.2.3 Documentation of AI system design and development

*ISO/IEC 42001:2023 Annex A · A.6 AI system life cycle · worked example in SimpleRisk Core · part of [the example set](../README.md)*

## Why this control

- **The design of AI-05 lives in one person's head.** If the IT technician is away or leaves, nobody can explain why the model was built the way it was.
- **Design records let others check the work.** The data protection lead can only review choices such as which borrowing fields feed the model if those choices are written down.
- **Supplier systems need the same record, held by the supplier.** For AI-01 and AI-02 the school files the supplier's design summary and asks for an update at each major version.

## The control

In plain words, A.6.2.3 asks the organisation to record how each AI system was designed and developed, including the main choices made and the reasons for them. In SimpleRisk the control is entered under **Governance → Define Control Frameworks → Create Controls**.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Control Short Name | Documentation of AI system design and development |
| Control Long Name | Design and development decisions for each AI system are recorded and kept current |
| Control Number | A.6.2.3 |
| Control Description | The Head of IT keeps a design record for AI-05 covering architecture, model choice, input features, training approach, evaluation method, decisions and their reasons, and known limits. For supplier systems, the system owner obtains and files the supplier's design summary. |
| Supplemental Guidance | A decision log in the code repository (date, decision, options considered, reason, who agreed) is enough. Record the versions of open-source libraries used. Update the record whenever the model is retrained or a feature is added or dropped. |
| Control Class · Phase · Family · Priority | Administrative · Map · AI system life cycle · Medium |
| Mapped Control Frameworks | ISO/IEC 42001:2023, mapped by Add Mapping |
| Mitigation Percent | 30 |

**AI systems this example touches:** [AI-05 Library reading recommender](../ai-systems/README.md#ai-05), [AI-01 Learner progress early-warning analytics](../ai-systems/README.md#ai-01), [AI-02 AI marking and feedback assistant](../ai-systems/README.md#ai-02)

**Related:** ISO/IEC 27001:2022 A.5.37; A.8.27 · NIST AI RMF MAP 2 · ISO/IEC 23894:2023 6.7 ([crosswalk](../docs/framework-crosswalk.md))

## The linked AI risk

Entered under **Risk Management → Submit Risk**, with Classic scoring.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Subject | AI-05 design choices are not written down, so the system cannot be reviewed, fixed or handed over |
| Category | AI development |
| Site/Location | Main campus |
| Control Regulation · Control Number | ISO/IEC 42001:2023 · A.6.2.3 |
| Affected Assets | Reading recommender (AI-05) code, model and training pipeline; supplier design summaries for AI-01 and AI-02 |
| Owner | Head of IT (the Owner's Manager is the deputy head (academic)) |
| Risk Source | People |
| ISO/IEC 42001 Annex C reference | C.2.6 Maintainability |
| Risk Scoring Method | Classic |
| Current Likelihood | High: the IT team is one technician and a part-time assistant, and IT posts at the school have changed hands often |
| Current Impact | Low: AI-05 only makes suggestions and can be switched off, so the main loss is time and rework rather than harm to learners |
| Risk Assessment | If the developer leaves, the next person inherits a model with no record of which data it was trained on, why certain features were dropped, or how it was tested. Fixing a fault or retraining safely would mean starting again. For supplier systems, the school cannot answer a parent's question about how AI-01 reaches a flag without the supplier's summary on file. |

SimpleRisk has no field for the Annex C reference. Put it in the risk's Additional Notes, or add it as a custom field if you have the Customization Extra.

## The mitigation plan

Planned on the risk's **Mitigation** tab, with A.6.2.3 attached in the Mitigation controls card so a failed test shows against this risk.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Planning Strategy | Mitigate |
| Planned Mitigation Date | End of the current term |
| Mitigation Effort | Minor |
| Mitigation Cost | Your lowest cost range (staff time) |
| Mitigation Owner · Team | Head of IT |
| Mitigation Percent | 30 |
| Current Solution | AI-05 has code comments and a short readme. No supplier design summaries are on file. |
| Security Requirements | A design record for AI-05 with a dated decision log; library versions recorded; the record updated at each retraining; supplier design summaries for AI-01 and AI-02 filed and checked at each major version. |
| Security Recommendations | Ask the part-time IT assistant to read the design record and explain AI-05 back, as a quick test that someone else could take it over. |
| Mitigation controls | A.6.2.3 Documentation of AI system design and development |

## The compliance test

Defined under **Compliance → Define Tests**, against the A.6.2.3 control.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Test Name | Design record check |
| Control Name | Documentation of AI system design and development (A.6.2.3) |
| Tester · Additional Stakeholders | Deputy head (academic) · data protection lead |
| Schedule · Test Frequency | Interval · 90 days |
| Audit Lead-In Days | 14 |
| Objective | Show that the AI-05 design record is complete and current, and that supplier design summaries are on file. |
| Approximate Time | 90 minutes |
| Tags | ai design, documentation |

**Test Steps**

1. Open the AI-05 design record and check it covers architecture, model choice, input features, training approach, evaluation method and known limits.
2. Compare the date of the last design record entry with the date of the last model retraining or code release.
3. Pick two entries from the decision log and check each gives the options considered, the reason and who agreed.
4. Check that the library versions in the record match those in the repository's requirements file.
5. Open the supplier folders for AI-01 and AI-02 and check a design summary is filed for the version in use.

**Expected Results** (the pass criteria)

- The design record covers all six required areas.
- The last entry is dated on or after the last retraining or release.
- Both sampled decisions record options, reason and approver.
- Library versions match the repository with no differences.
- A design summary is on file for the current version of both AI-01 and AI-02.

Any missed criterion means **Fail**. A test that could not be run at all is **Inconclusive**.

**Evidence to upload on the audit**

- A copy of the AI-05 design record with its last updated date.
- The two sampled decision log entries.
- The supplier design summaries for AI-01 and AI-02, with version numbers.

If the result is Fail, link the audit to the risk above so the failure shows on the risk register.

## Review cadence

| What | How often | Who | Where |
| --- | --- | --- | --- |
| Design record update | At every retraining, release or design change | Head of IT | Outside SimpleRisk (code repository) |
| Design record check (the audit) | Every 90 days, raised 14 days ahead | Deputy head (academic), with the data protection lead | Compliance → Manage Audits (Active Audits) |
| Risk management review | As the risk's Next Review Date sets it, at least each term | Deputy head (academic) | Risk Management → Perform Reviews |
| Supplier design summary request | At each major supplier version | System owner | Governance (control) and the supplier folder |

## Entering it in SimpleRisk

Follow the [eight steps in the README](../README.md#entering-an-example-in-simplerisk), using the tables above. For a portfolio, screenshot the control, the mitigation, the test and the first audit.
