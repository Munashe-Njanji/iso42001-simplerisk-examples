# A.6.1.2 Objectives for responsible development of AI system

*ISO/IEC 42001:2023 Annex A · A.6 AI system life cycle · worked example in SimpleRisk Core · part of [the example set](../README.md)*

## Why this control

- **The school now builds as well as buys.** The IT team is building the library reading recommender (AI-05), so the school is an AI producer and needs its own goals for how that work is done.
- **Goals turn the policy into design choices.** An objective such as "no learner is only ever shown books below their reading age" gives the developer something to design and test against.
- **The same goals shape what is asked of suppliers.** For the early-warning analytics (AI-01) and the marking assistant (AI-02), the objectives become written requirements and acceptance tests.

## The control

In plain words, A.6.1.2 asks the organisation to set and record objectives that guide the responsible development of its AI systems, and to build steps into the development life cycle that meet them. In SimpleRisk the control is entered under **Governance → Define Control Frameworks → Create Controls**.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Control Short Name | Objectives for responsible development of AI system |
| Control Long Name | Recorded responsible development objectives guide every AI system the school builds or specifies |
| Control Number | A.6.1.2 |
| Control Description | The AI working group sets a short list of responsible development objectives (fairness, privacy, transparency, human oversight, safety for children), each with a measure. The Head of IT applies them to AI-05 at each design stage, and the deputy head (academic) turns them into requirements for supplier systems. |
| Supplemental Guidance | Keep to five to eight objectives, each with a measure a tester can check, for example "suggestions for learners in the lowest reading-age band include at least 20% of books one level above". Link each objective to the AI policy and to the impact assessment that raised it. Record in the design notes where each objective is met. |
| Control Class · Phase · Family · Priority | Administrative · Govern · AI system life cycle · Medium |
| Mapped Control Frameworks | ISO/IEC 42001:2023, mapped by Add Mapping |
| Mitigation Percent | 25 |

**AI systems this example touches:** [AI-05 Library reading recommender](../ai-systems/README.md#ai-05), [AI-01 Learner progress early-warning analytics](../ai-systems/README.md#ai-01), [AI-02 AI marking and feedback assistant](../ai-systems/README.md#ai-02)

**Related:** ISO/IEC 27001:2022 A.8.25 · NIST AI RMF GOVERN 1; MAP 1 · ISO/IEC 23894:2023 5.4.2 ([crosswalk](../docs/framework-crosswalk.md))

## The linked AI risk

Entered under **Risk Management → Submit Risk**, with Classic scoring.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Subject | AI-05 is built to whatever works technically, with no agreed responsible goals |
| Category | AI development |
| Site/Location | Main campus |
| Control Regulation · Control Number | ISO/IEC 42001:2023 · A.6.1.2 |
| Affected Assets | Library reading recommender (AI-05), borrowing history and reading-age scores, requirements given to AI suppliers |
| Owner | Head of IT (the Owner's Manager is the deputy head (academic)) |
| Risk Source | Process |
| ISO/IEC 42001 Annex C reference | C.2.5 Fairness |
| Risk Scoring Method | Classic |
| Current Likelihood | Medium: one developer is building AI-05 alone, and the AI policy says what is not allowed but not what good development looks like |
| Current Impact | Medium: a recommender that narrows choices for weaker readers harms a small group of Form 1 and 2 learners, and the harm is slow to show |
| Risk Assessment | Without set objectives, the developer tunes AI-05 for how often suggestions are borrowed. Weaker readers may only ever see easy books, boys and girls may be steered to different genres by default, and the school cannot show a reviewer that fairness and privacy were goals from the start. Supplier systems are judged on features alone for the same reason. |

SimpleRisk has no field for the Annex C reference. Put it in the risk's Additional Notes, or add it as a custom field if you have the Customization Extra.

## The mitigation plan

Planned on the risk's **Mitigation** tab, with A.6.1.2 attached in the Mitigation controls card so a failed test shows against this risk.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Planning Strategy | Mitigate |
| Planned Mitigation Date | End of the current term |
| Mitigation Effort | Minor |
| Mitigation Cost | Your lowest cost range (staff time) |
| Mitigation Owner · Team | Head of IT · AI working group |
| Mitigation Percent | 25 |
| Current Solution | The AI policy lists uses that are not allowed. AI-05 has a one-page project brief that mentions accuracy only. |
| Security Requirements | A written list of responsible development objectives with a measure for each; approval by the AI working group; a trace from each objective to the AI-05 design notes and tests; the same objectives used in the supplier requirements template. |
| Security Recommendations | Set the objectives before AI-05 reaches its first training run, so they shape the data and the model rather than being checked at the end. |
| Mitigation controls | A.6.1.2 Objectives for responsible development of AI system |

## The compliance test

Defined under **Compliance → Define Tests**, against the A.6.1.2 control.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Test Name | Responsible development objectives check |
| Control Name | Objectives for responsible development of AI system (A.6.1.2) |
| Tester · Additional Stakeholders | Deputy head (academic) · data protection lead |
| Schedule · Test Frequency | Interval · 365 days |
| Audit Lead-In Days | 30 |
| Objective | Show that responsible development objectives are set, approved, measurable and traced into AI-05 and into supplier requirements. |
| Approximate Time | 2 hours |
| Tags | ai development, objectives |

**Test Steps**

1. Open the responsible development objectives and check the approval date and the AI working group minute that approved them.
2. Check that each objective has a measure with a number or a clear yes or no test.
3. Pick three objectives and trace each one to the AI-05 design notes and to a dated test result.
4. Open the current supplier requirements template and check that the objectives that apply to bought systems appear in it.
5. Ask the Head of IT to show one design choice in AI-05 that changed because of an objective.

**Expected Results** (the pass criteria)

- The objectives were approved by the AI working group within the last 12 months.
- Every objective has a stated measure.
- All three sampled objectives trace to a design note and a dated test result.
- The supplier requirements template includes every objective that applies to bought systems.
- The Head of IT shows at least one recorded design change linked to an objective.

Any missed criterion means **Fail**. A test that could not be run at all is **Inconclusive**.

**Evidence to upload on the audit**

- The objectives document with the working group minute reference.
- The trace table for the three sampled objectives.
- The supplier requirements template, with its version and date.
- Tester notes from the conversation with the Head of IT.

If the result is Fail, link the audit to the risk above so the failure shows on the risk register.

## Review cadence

| What | How often | Who | Where |
| --- | --- | --- | --- |
| Objectives review | Once a year, and before a new AI system is built or bought | AI working group | Governance (control) and the working group minutes |
| Objectives check (the audit) | Every 365 days, raised 30 days ahead | Deputy head (academic), with the data protection lead | Compliance → Manage Audits (Active Audits) |
| Risk management review | As the risk's Next Review Date sets it, at least each term | Deputy head (academic) | Risk Management → Perform Reviews |
| Design stage check against objectives | At each AI-05 design stage | Head of IT | Outside SimpleRisk (project folder) |

## Entering it in SimpleRisk

Follow the [eight steps in the README](../README.md#entering-an-example-in-simplerisk), using the tables above. For a portfolio, screenshot the control, the mitigation, the test and the first audit.
