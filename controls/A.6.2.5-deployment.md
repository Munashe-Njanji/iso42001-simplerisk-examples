# A.6.2.5 AI system deployment

*ISO/IEC 42001:2023 Annex A · A.6 AI system life cycle · worked example in SimpleRisk Core · part of [the example set](../README.md)*

## Why this control

- **Supplier updates can switch AI features on overnight.** A student information system update could open the early-warning flags (AI-01) to every staff account, or to the parent portal, without anyone deciding to.
- **Going live is the point where learners are first affected.** Extending the marking assistant (AI-02) beyond the pilot departments, or releasing AI-05 to Forms 1 and 2, should happen on a plan, not by default.
- **A plan includes a way back.** If the website chatbot (AI-03) starts giving wrong admissions answers, the office needs to know how to switch it off within minutes.

## The control

In plain words, A.6.2.5 asks the organisation to plan and record how each AI system is released into use, and to confirm the conditions for release are met before it goes live. In SimpleRisk the control is entered under **Governance → Define Control Frameworks → Create Controls**.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Control Short Name | AI system deployment |
| Control Long Name | No AI system or major AI change goes live without an approved deployment plan and go-live checks |
| Control Number | A.6.2.5 |
| Control Description | For each new AI system, major supplier update or AI-05 release, the system owner prepares a deployment plan covering scope of users, access permissions, settings, user briefing, information for learners and parents, monitoring for the first weeks and a rollback route. The AI working group approves go-live once the checks pass. |
| Supplemental Guidance | Ask suppliers to give notice of AI feature changes in the contract, and keep new AI features switched off until approved. Check access roles in a test account before go-live. Release in stages where possible, for example one form group before the year group. Record the go-live date and the version deployed. |
| Control Class · Phase · Family · Priority | Technical · Manage · AI system life cycle · High |
| Mapped Control Frameworks | ISO/IEC 42001:2023, mapped by Add Mapping |
| Mitigation Percent | 30 |

**AI systems this example touches:** [AI-01 Learner progress early-warning analytics](../ai-systems/README.md#ai-01), [AI-02 AI marking and feedback assistant](../ai-systems/README.md#ai-02), [AI-03 Website enquiry chatbot](../ai-systems/README.md#ai-03), [AI-05 Library reading recommender](../ai-systems/README.md#ai-05)

**Related:** ISO/IEC 27001:2022 A.8.31; A.8.32 · NIST AI RMF MANAGE 1 · ISO/IEC 23894:2023 6.5.3 ([crosswalk](../docs/framework-crosswalk.md))

## The linked AI risk

Entered under **Risk Management → Submit Risk**, with Classic scoring.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Subject | An AI system or new AI feature goes live without checks, with the wrong access or settings |
| Category | AI operations |
| Site/Location | Main campus |
| Control Regulation · Control Number | ISO/IEC 42001:2023 · A.6.2.5 |
| Affected Assets | Early-warning analytics (AI-01), marking assistant (AI-02), website chatbot (AI-03), reading recommender (AI-05), the student information system and parent portal |
| Owner | Head of IT (the Owner's Manager is the headteacher) |
| Risk Source | External |
| ISO/IEC 42001 Annex C reference | C.3.1 Complexity of environment |
| Risk Scoring Method | Classic |
| Current Likelihood | Medium: the main suppliers push updates each term, and one update last year added a feature the school had not asked for |
| Current Impact | High: early-warning flags shown to the wrong staff or to parents would label learners unfairly and break the purpose they were collected for |
| Risk Assessment | AI features sit inside larger systems the school does not control. Without a deployment gate, a supplier update may switch on a new AI function with permissive defaults, and the school finds out from a parent. In-house releases of AI-05 may go to all learners at once with no plan to roll back. Staff are not briefed, so outputs are misread from the first day. |

SimpleRisk has no field for the Annex C reference. Put it in the risk's Additional Notes, or add it as a custom field if you have the Customization Extra.

## The mitigation plan

Planned on the risk's **Mitigation** tab, with A.6.2.5 attached in the Mitigation controls card so a failed test shows against this risk.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Planning Strategy | Mitigate |
| Planned Mitigation Date | End of the current term |
| Mitigation Effort | Minor |
| Mitigation Cost | Your lowest cost range (staff time) |
| Mitigation Owner · Team | Head of IT · system owners |
| Mitigation Percent | 30 |
| Current Solution | Supplier release notes are read when time allows. There is no go-live checklist for AI features. |
| Security Requirements | A deployment plan template; a go-live checklist covering access, settings, briefing, notices and rollback; AI working group approval before go-live; contract terms requiring notice of AI feature changes; a record of version and go-live date for each deployment. |
| Security Recommendations | Keep a test account for each role (teacher, form tutor, parent) and use it to check what each role sees before every AI go-live. |
| Mitigation controls | A.6.2.5 AI system deployment |

## The compliance test

Defined under **Compliance → Define Tests**, against the A.6.2.5 control.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Test Name | AI deployment check |
| Control Name | AI system deployment (A.6.2.5) |
| Tester · Additional Stakeholders | Data protection lead · deputy head (academic) |
| Schedule · Test Frequency | Interval · 90 days |
| Audit Lead-In Days | 14 |
| Objective | Show that every AI deployment in the period followed an approved plan and passed its go-live checks. |
| Approximate Time | 3 hours |
| Tags | ai deployment, change |

**Test Steps**

1. List every AI deployment, major supplier AI update and AI-05 release in the last 90 days from the change log and supplier release notes.
2. For each, check that a deployment plan exists and was approved before the go-live date.
3. Check that each go-live checklist is complete, including the rollback route.
4. Log in with the parent and teacher test accounts and confirm that what each role sees in AI-01 matches the approved access.
5. Ask the office staff on duty how they would switch off the AI-03 chatbot, and time the answer against the written rollback steps.

**Expected Results** (the pass criteria)

- Every AI deployment in the period has an approved plan dated before go-live.
- 100% of go-live checklists are complete.
- The parent test account shows no AI-01 flags, and the teacher account sees only their own form groups.
- The office staff describe the AI-03 rollback steps correctly and can carry them out in under 10 minutes.

Any missed criterion means **Fail**. A test that could not be run at all is **Inconclusive**.

**Evidence to upload on the audit**

- The list of deployments with plan approval dates.
- The completed go-live checklists.
- Screenshots from the test accounts, dated within the audit window.

If the result is Fail, link the audit to the risk above so the failure shows on the risk register.

## Review cadence

| What | How often | Who | Where |
| --- | --- | --- | --- |
| Go-live approval | Before each AI deployment or major AI update | AI working group | Governance (control) and the working group minutes |
| Deployment check (the audit) | Every 90 days, raised 14 days ahead | Data protection lead, with the deputy head (academic) | Compliance → Manage Audits (Active Audits) |
| Risk management review | As the risk's Next Review Date sets it, at least each term | Headteacher | Risk Management → Perform Reviews |
| Supplier release note review | On receipt of each release note | Head of IT | Outside SimpleRisk (change log) |

## Entering it in SimpleRisk

Follow the [eight steps in the README](../README.md#entering-an-example-in-simplerisk), using the tables above. For a portfolio, screenshot the control, the mitigation, the test and the first audit.
