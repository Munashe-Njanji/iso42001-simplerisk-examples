# A.10.3 Suppliers

*ISO/IEC 42001:2023 Annex A · A.10 Third-party and customer relationships · worked example in SimpleRisk Core · part of [the example set](../README.md)*

## Why this control

- **Suppliers change models without asking.** An update to the AI-writing indicator (AI-06) can shift scores overnight and change how many learners are questioned.
- **School data may train their models.** Unless the contract says no, essays sent to AI-02 or prompts typed into AI-04 could be used to improve a supplier's product.
- **Some offers should be refused.** The facial recognition proposal (AI-07) showed the school needs a set way to judge an AI supplier before it signs anything.

## The control

In plain words, A.10.3 asks the organisation to have a process that makes sure the AI services, products and materials it gets from suppliers fit its own approach to responsible AI. In SimpleRisk the control is entered under **Governance → Define Control Frameworks → Create Controls**.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Control Short Name | Suppliers |
| Control Long Name | AI suppliers are checked before contract and each year against the school's responsible AI requirements |
| Control Number | A.10.3 |
| Control Description | Before buying any AI system or AI feature, the bursar and Head of IT check the supplier against a set of AI requirements: no training on school data without written agreement, notice of model changes, breach notice fast enough for the school to meet SI 155 of 2024, sub-processors listed, documentation of limits and performance, support for s14 and s25 requests, and exit and deletion terms. Suppliers in use are reviewed each year. |
| Supplemental Guidance | Turn the requirements into a short questionnaire, score the answers and record the decision. Where a supplier cannot meet a requirement, record the gap and the extra control the school puts in place, or say no. For AI-05, apply the same check to the open-source libraries the IT team uses: licence, maintenance and known security issues. |
| Control Class · Phase · Family · Priority | Administrative · Manage · Third-party and customer relationships · High |
| Mapped Control Frameworks | ISO/IEC 42001:2023, mapped by Add Mapping |
| Mitigation Percent | 30 |

**AI systems this example touches:** [AI-01 Learner progress early-warning analytics](../ai-systems/README.md#ai-01), [AI-02 AI marking and feedback assistant](../ai-systems/README.md#ai-02), [AI-03 Website enquiry chatbot](../ai-systems/README.md#ai-03), [AI-04 Staff generative AI assistant](../ai-systems/README.md#ai-04), [AI-06 AI-writing indicator in the plagiarism checker](../ai-systems/README.md#ai-06), [AI-07 Facial recognition attendance (proposed)](../ai-systems/README.md#ai-07)

**Related:** ISO/IEC 27001:2022 A.5.19 to A.5.23 · NIST AI RMF GOVERN 6; MANAGE 3 · ISO/IEC 23894:2023 6.4.2; 6.5 ([crosswalk](../docs/framework-crosswalk.md))

## The linked AI risk

Entered under **Risk Management → Submit Risk**, with Classic scoring.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Subject | An AI supplier changes, reuses or exposes school data in ways the school never agreed |
| Category | Third-party AI |
| Site/Location | Main campus |
| Control Regulation · Control Number | ISO/IEC 42001:2023 · A.10.3 |
| Affected Assets | Learner essays, marks and attendance held by suppliers, AI-06 scores, staff prompts, supplier contracts |
| Owner | Bursar (the Owner's Manager is the headteacher) |
| Risk Source | External |
| ISO/IEC 42001 Annex C reference | C.2.6 Maintainability |
| Risk Scoring Method | Classic |
| Current Likelihood | High: AI suppliers update their models several times a year and most contracts are on standard terms |
| Current Impact | High: silent model changes or reuse of learner work could produce unfair outcomes and a data protection breach |
| Risk Assessment | The school buys most of its AI. Supplier contracts were signed before any AI requirements existed, so they may allow training on learner essays or staff prompts, give no notice of model changes, and promise breach notice on a timescale that would not let the school meet the 24-hour POTRAZ limit in SI 155 of 2024. A model update to AI-06 or AI-01 could change outcomes for learners with no warning. |

SimpleRisk has no field for the Annex C reference. Put it in the risk's Additional Notes, or add it as a custom field if you have the Customization Extra.

## The mitigation plan

Planned on the risk's **Mitigation** tab, with A.10.3 attached in the Mitigation controls card so a failed test shows against this risk.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Planning Strategy | Mitigate |
| Planned Mitigation Date | End of the current term |
| Mitigation Effort | Considerable |
| Mitigation Cost | A middle cost range (staff time and possible legal review of contract changes) |
| Mitigation Owner · Team | Bursar · Head of IT · data protection lead |
| Mitigation Percent | 30 |
| Current Solution | Procurement checks price and references only. The AI-07 proposal was refused after an impact assessment, not a supplier check. |
| Security Requirements | An AI supplier questionnaire; a scored decision before purchase; contract clauses on training, model change notice, breach notice, sub-processors and deletion; a yearly review of each AI supplier; recorded gaps with extra controls. |
| Security Recommendations | Add the questionnaire to the purchase order form so any spend on software with AI features triggers it. |
| Mitigation controls | A.10.3 Suppliers |

## The compliance test

Defined under **Compliance → Define Tests**, against the A.10.3 control.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Test Name | Yearly AI supplier review |
| Control Name | Suppliers (A.10.3) |
| Tester · Additional Stakeholders | Data protection lead · Head of IT |
| Schedule · Test Frequency | Interval · 365 days |
| Audit Lead-In Days | 30 |
| Objective | Show that every AI supplier was checked against the school's requirements and that contract terms and supplier behaviour match them. |
| Approximate Time | 4 hours |
| Tags | suppliers, procurement, third party |

**Test Steps**

1. List all AI suppliers in use and confirm a scored questionnaire is on file for each, with its date.
2. Check each contract or order for clauses on training with school data, model change notice, breach notice, sub-processors and deletion.
3. Compare the model change notices received in the year with the release notes each supplier published.
4. Pick one recorded gap and confirm the extra control is in place.
5. Check that each AI purchase in the year had a questionnaire completed before the order date.

**Expected Results** (the pass criteria)

- Every AI supplier in use has a scored questionnaire dated within the last 12 months.
- Every contract has all five clauses, or the gap is recorded with an extra control.
- Every model change in the published release notes was notified to the school.
- The sampled extra control is in place and working.
- Every AI purchase in the year had a questionnaire completed before the order date.

Any missed criterion means **Fail**. A test that could not be run at all is **Inconclusive**.

**Evidence to upload on the audit**

- Completed questionnaires with scoring.
- The contract clause checklist for each supplier.
- Model change notices and the release note comparison.
- Purchase orders with questionnaire dates.

If the result is Fail, link the audit to the risk above so the failure shows on the risk register.

## Review cadence

| What | How often | Who | Where |
| --- | --- | --- | --- |
| Supplier check | Before any AI purchase or renewal | Bursar with the Head of IT | Outside SimpleRisk (procurement file) |
| AI supplier review (the audit) | Every 365 days, raised 30 days ahead | Data protection lead, with the Head of IT | Compliance → Manage Audits (Active Audits) |
| Risk management review | As the risk's Next Review Date sets it, at least each term | Headteacher | Risk Management → Perform Reviews |
| Model change notices | As suppliers send them | Head of IT | Outside SimpleRisk (supplier record) |

## Entering it in SimpleRisk

Follow the [eight steps in the README](../README.md#entering-an-example-in-simplerisk), using the tables above. For a portfolio, screenshot the control, the mitigation, the test and the first audit.
