# A.6.2.2 AI system requirements and specification

*ISO/IEC 42001:2023 Annex A · A.6 AI system life cycle · worked example in SimpleRisk Core · part of [the example set](../README.md)*

## Why this control

- **The marking assistant was chosen from a demonstration.** Nobody wrote down what AI-02 must do, such as work with the department's own rubric or never keep learner names, so the pilot cannot be judged against anything.
- **Requirements are what acceptance tests check.** Without them, verification and validation (A.6.2.4) has no target.
- **Clear limits protect families.** Writing down that the website chatbot (AI-03) answers only from published pages, and hands fee questions to the bursar's office, stops wrong answers before launch.

## The control

In plain words, A.6.2.2 asks the organisation to set out and record the requirements for each new AI system, or major change to one, covering what it must do, how well, and within what limits. In SimpleRisk the control is entered under **Governance → Define Control Frameworks → Create Controls**.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Control Short Name | AI system requirements and specification |
| Control Long Name | Every new or changed AI system has a written, approved requirements specification |
| Control Number | A.6.2.2 |
| Control Description | Before any AI system is built, bought or materially changed, the system owner writes a requirements specification covering purpose, users and affected people, functions, performance targets, data limits, human oversight, transparency and legal needs. The AI working group approves it. |
| Supplemental Guidance | Use one template for in-house and supplier systems. For supplier systems the specification becomes the basis of the questions put to suppliers and of the acceptance tests. Include "must not" requirements, for example "must not be used for coursework submitted to an exam board". Give each requirement an ID so tests can point to it. |
| Control Class · Phase · Family · Priority | Administrative · Map · AI system life cycle · Medium |
| Mapped Control Frameworks | ISO/IEC 42001:2023, mapped by Add Mapping |
| Mitigation Percent | 40 |

**AI systems this example touches:** [AI-01 Learner progress early-warning analytics](../ai-systems/README.md#ai-01), [AI-02 AI marking and feedback assistant](../ai-systems/README.md#ai-02), [AI-03 Website enquiry chatbot](../ai-systems/README.md#ai-03), [AI-05 Library reading recommender](../ai-systems/README.md#ai-05)

**Related:** ISO/IEC 27001:2022 A.5.8; A.8.26 · NIST AI RMF MAP 1; MAP 3 · ISO/IEC 23894:2023 6.3 ([crosswalk](../docs/framework-crosswalk.md))

## The linked AI risk

Entered under **Risk Management → Submit Risk**, with Classic scoring.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Subject | AI systems are adopted or built without written requirements, so nobody can say whether they are fit for purpose |
| Category | AI acquisition and development |
| Site/Location | Main campus |
| Control Regulation · Control Number | ISO/IEC 42001:2023 · A.6.2.2 |
| Affected Assets | Marking assistant (AI-02), website chatbot (AI-03), reading recommender (AI-05), early-warning analytics (AI-01) |
| Owner | Deputy head (academic) (the Owner's Manager is the headteacher) |
| Risk Source | Process |
| ISO/IEC 42001 Annex C reference | C.3.7 Technology readiness |
| Risk Scoring Method | Classic |
| Current Likelihood | Low: new AI purchases now pass through the AI working group, and only one or two systems are added each year |
| Current Impact | Medium: a system that does not fit wastes budget and teacher time, and missing rules such as a hand-over to staff can mislead parents |
| Risk Assessment | Without a specification, the school accepts whatever a supplier's product does by default. AI-02 may give feedback that does not follow the rubric, AI-03 may answer fee questions it should hand to the bursar's office, and AI-05 may be built with no limit on the data it draws on. In any dispute with a supplier there is nothing in writing to rely on. |

SimpleRisk has no field for the Annex C reference. Put it in the risk's Additional Notes, or add it as a custom field if you have the Customization Extra.

## The mitigation plan

Planned on the risk's **Mitigation** tab, with A.6.2.2 attached in the Mitigation controls card so a failed test shows against this risk.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Planning Strategy | Mitigate |
| Planned Mitigation Date | End of the current term |
| Mitigation Effort | Minor |
| Mitigation Cost | Your lowest cost range (staff time) |
| Mitigation Owner · Team | Deputy head (academic) · system owners |
| Mitigation Percent | 40 |
| Current Solution | Purchase decisions are recorded in a short email. AI-05 has a project brief with no numbered requirements. |
| Security Requirements | A requirements template; a completed, approved specification for each system in the inventory, written after the fact for those already in use; numbered requirements linked to tests; "must not" requirements recorded; supplier responses kept against each requirement. |
| Security Recommendations | Write the AI-02 specification before the pilot review, so the decision to continue or stop rests on agreed criteria rather than impressions. |
| Mitigation controls | A.6.2.2 AI system requirements and specification |

## The compliance test

Defined under **Compliance → Define Tests**, against the A.6.2.2 control.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Test Name | Requirements specification check |
| Control Name | AI system requirements and specification (A.6.2.2) |
| Tester · Additional Stakeholders | Head of IT · bursar |
| Schedule · Test Frequency | Interval · 365 days |
| Audit Lead-In Days | 14 |
| Objective | Show that each AI system has an approved specification with numbered, testable requirements. |
| Approximate Time | 3 hours |
| Tags | ai requirements, acquisition |

**Test Steps**

1. Compare the AI system inventory with the requirements register and list any system without a specification.
2. Open three specifications and check that each has an approval date and the AI working group as approver.
3. In each sampled specification, count the requirements that have a measure or a clear yes or no test.
4. Check that each sampled specification includes at least one "must not" requirement and a human oversight rule.
5. For one supplier system, check the supplier's written response against each requirement.

**Expected Results** (the pass criteria)

- Every system in use, in pilot or in development has an approved specification.
- At least 90% of the requirements in the sampled specifications are testable.
- Each sampled specification records at least one "must not" requirement and a human oversight rule.
- The supplier's response covers 100% of the requirements in its specification.

Any missed criterion means **Fail**. A test that could not be run at all is **Inconclusive**.

**Evidence to upload on the audit**

- An export of the requirements register.
- The three sampled specifications with their approval records.
- The supplier's dated written response.

If the result is Fail, link the audit to the risk above so the failure shows on the risk register.

## Review cadence

| What | How often | Who | Where |
| --- | --- | --- | --- |
| Specification sign-off | Before each new system or major change | AI working group | Governance (control) and the working group minutes |
| Requirements check (the audit) | Every 365 days, raised 14 days ahead | Head of IT, with the bursar | Compliance → Manage Audits (Active Audits) |
| Risk management review | As the risk's Next Review Date sets it, at least each term | Headteacher | Risk Management → Perform Reviews |
| Purchase approval | At each AI purchase or renewal | Bursar | Outside SimpleRisk (purchase records) |

## Entering it in SimpleRisk

Follow the [eight steps in the README](../README.md#entering-an-example-in-simplerisk), using the tables above. For a portfolio, screenshot the control, the mitigation, the test and the first audit.
