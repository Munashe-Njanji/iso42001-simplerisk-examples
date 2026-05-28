# A.6.1.3 Processes for responsible AI system design and development

*ISO/IEC 42001:2023 Annex A · A.6 AI system life cycle · worked example in SimpleRisk Core · part of [the example set](../README.md)*

## Why this control

- **One person builds, tests and runs AI-05.** Without a defined process, steps such as impact assessment, data protection review and sign-off depend on memory.
- **Stages make problems cheaper to fix.** A gate before training data is pulled catches a privacy problem before it is built into a model.
- **The process outlives the developer.** If the IT technician leaves, a written process lets the next person carry on without guessing what was done.

## The control

In plain words, A.6.1.3 asks the organisation to define and record the processes it follows to design and develop AI systems responsibly, from the first idea through to release. In SimpleRisk the control is entered under **Governance → Define Control Frameworks → Create Controls**.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Control Short Name | Processes for responsible AI system design and development |
| Control Long Name | A defined, staged process governs how the school designs and builds AI systems |
| Control Number | A.6.1.3 |
| Control Description | A short development procedure sets the stages for in-house AI work (idea and impact screening, requirements, data, build, verification, deployment approval, retirement), the gate at the end of each stage, who signs it off and what records are kept. |
| Supplemental Guidance | Fit it to a team of one or two: a checklist per stage is enough. Because there is no second developer, require the deputy head (academic) or the data protection lead to sign the data and deployment gates. Point to the impact assessment process (A.5.2) at the idea stage and to the change process for any retraining. |
| Control Class · Phase · Family · Priority | Administrative · Govern · AI system life cycle · Medium |
| Mapped Control Frameworks | ISO/IEC 42001:2023, mapped by Add Mapping |
| Mitigation Percent | 35 |

**AI systems this example touches:** [AI-05 Library reading recommender](../ai-systems/README.md#ai-05)

**Related:** ISO/IEC 27001:2022 A.8.25; A.8.27 · NIST AI RMF GOVERN 1; MAP 2 · ISO/IEC 23894:2023 6.1 ([crosswalk](../docs/framework-crosswalk.md))

## The linked AI risk

Entered under **Risk Management → Submit Risk**, with Classic scoring.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Subject | AI-05 moves from idea to live use without defined stages or an independent sign-off |
| Category | AI development |
| Site/Location | Main campus |
| Control Regulation · Control Number | ISO/IEC 42001:2023 · A.6.1.3 |
| Affected Assets | Library reading recommender (AI-05), its training data and code repository, IT team time |
| Owner | Head of IT (the Owner's Manager is the deputy head (academic)) |
| Risk Source | Process |
| ISO/IEC 42001 Annex C reference | C.3.6 System life cycle issues |
| Risk Scoring Method | Classic |
| Current Likelihood | High: the IT team is one or two people, development is fitted around support calls, and no development procedure exists today |
| Current Impact | Medium: skipped steps could expose pseudonymised learner data or release an untested model to Form 1 and 2 learners, though the system only makes suggestions |
| Risk Assessment | The developer works through AI-05 informally. The impact assessment, data protection review and test sign-off happen only if remembered, and nobody but the developer sees the work before release. A problem found late, such as names left in the training extract, is costly to unpick and may already have reached learners. |

SimpleRisk has no field for the Annex C reference. Put it in the risk's Additional Notes, or add it as a custom field if you have the Customization Extra.

## The mitigation plan

Planned on the risk's **Mitigation** tab, with A.6.1.3 attached in the Mitigation controls card so a failed test shows against this risk.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Planning Strategy | Mitigate |
| Planned Mitigation Date | End of the current term |
| Mitigation Effort | Minor |
| Mitigation Cost | Your lowest cost range (staff time) |
| Mitigation Owner · Team | Head of IT · deputy head (academic) |
| Mitigation Percent | 35 |
| Current Solution | AI-05 work is tracked in the technician's own task list. There are no stage gates and no second sign-off. |
| Security Requirements | A written development procedure with named stages; a gate checklist for each stage; a second-person sign-off at the data and deployment gates; records kept in the project folder; the procedure approved by the AI working group. |
| Security Recommendations | Run AI-05 through the procedure for the stages already done, and record any gaps as findings rather than starting the project again. |
| Mitigation controls | A.6.1.3 Processes for responsible AI system design and development |

## The compliance test

Defined under **Compliance → Define Tests**, against the A.6.1.3 control.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Test Name | AI development process check |
| Control Name | Processes for responsible AI system design and development (A.6.1.3) |
| Tester · Additional Stakeholders | Data protection lead · deputy head (academic) |
| Schedule · Test Frequency | Interval · 365 days |
| Audit Lead-In Days | 30 |
| Objective | Show that in-house AI work follows the approved stages, with gate records and an independent sign-off. |
| Approximate Time | 2 hours |
| Tags | ai development, life cycle |

**Test Steps**

1. Open the development procedure and check that it is approved and lists the stages, gates and sign-off roles.
2. Open the AI-05 project folder and list the stages the project has passed.
3. For each passed stage, check that the gate checklist is complete, dated and signed.
4. Check that the data and deployment gates carry a signature from someone other than the developer.
5. Check that the impact assessment (IA-05) is referenced at the idea stage and compare its date with the start of the data stage.

**Expected Results** (the pass criteria)

- The procedure is approved and was reviewed in the last 12 months.
- Every passed stage of AI-05 has a completed gate checklist.
- 100% of data and deployment gates have a second-person signature.
- IA-05 was completed before the data stage began, going by the dates.

Any missed criterion means **Fail**. A test that could not be run at all is **Inconclusive**.

**Evidence to upload on the audit**

- The development procedure with its approval record.
- The AI-05 gate checklists for each passed stage.
- The IA-05 cover page showing its completion date.

If the result is Fail, link the audit to the risk above so the failure shows on the risk register.

## Review cadence

| What | How often | Who | Where |
| --- | --- | --- | --- |
| Procedure review | Once a year, or after a lessons-learned review | Head of IT, approved by the AI working group | Governance (control) |
| Process check (the audit) | Every 365 days, raised 30 days ahead | Data protection lead, with the deputy head (academic) | Compliance → Manage Audits (Active Audits) |
| Risk management review | As the risk's Next Review Date sets it, at least each term | Deputy head (academic) | Risk Management → Perform Reviews |
| Stage gate sign-off | At the end of each development stage | Head of IT, with a second signature from the deputy head or data protection lead | Outside SimpleRisk (project folder) |

## Entering it in SimpleRisk

Follow the [eight steps in the README](../README.md#entering-an-example-in-simplerisk), using the tables above. For a portfolio, screenshot the control, the mitigation, the test and the first audit.
