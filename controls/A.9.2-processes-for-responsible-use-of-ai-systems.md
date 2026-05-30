# A.9.2 Processes for responsible use of AI systems

*ISO/IEC 42001:2023 Annex A · A.9 Use of AI systems · worked example in SimpleRisk Core · part of [the example set](../README.md)*

## Why this control

- **Human checks must be real.** The marking assistant (AI-02) suggests marks, and a busy teacher could accept them without reading. The process must make the teacher's review visible.
- **Misconduct needs a fair route.** An AI-06 score must lead to a conversation and other evidence, never straight to a sanction.
- **Generative AI use needs rules.** Staff use the generative AI assistant (AI-04) every day, so the acceptable use rules must say what can be entered and how output is checked.

## The control

In plain words, A.9.2 asks the organisation to define and record the processes for using its AI systems responsibly. In SimpleRisk the control is entered under **Governance → Define Control Frameworks → Create Controls**.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Control Short Name | Processes for responsible use of AI systems |
| Control Long Name | Each AI system is used through a written process with a recorded human check |
| Control Number | A.9.2 |
| Control Description | The AI governance lead sets a written use process for each AI system: who may use it, what goes in, the human check on the output, how decisions are recorded and how a learner or parent can challenge them. AI-02 marks and AI-06 misconduct cases need a recorded teacher decision before any outcome. |
| Supplemental Guidance | Keep each process to a page and link it from the user guide. For AI-02, the teacher records that they read the script and whether they changed the suggested band. For AI-06, follow the academic misconduct procedure: a conversation with the learner, other evidence, and head of department review. For AI-01, tutors log the action taken on each flag. This also supports s25 of the Cyber and Data Protection Act [Chapter 12:07], since no decision about a learner rests on AI alone. |
| Control Class · Phase · Family · Priority | Administrative · Manage · Use of AI systems · High |
| Mapped Control Frameworks | ISO/IEC 42001:2023, mapped by Add Mapping |
| Mitigation Percent | 35 |

**AI systems this example touches:** [AI-01 Learner progress early-warning analytics](../ai-systems/README.md#ai-01), [AI-02 AI marking and feedback assistant](../ai-systems/README.md#ai-02), [AI-04 Staff generative AI assistant](../ai-systems/README.md#ai-04), [AI-06 AI-writing indicator in the plagiarism checker](../ai-systems/README.md#ai-06)

**Related:** ISO/IEC 27001:2022 A.5.10 · NIST AI RMF GOVERN 1; MANAGE 2 · ISO/IEC 23894:2023 6.5 ([crosswalk](../docs/framework-crosswalk.md))

## The linked AI risk

Entered under **Risk Management → Submit Risk**, with Classic scoring.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Subject | AI output is acted on without the human check the school promised |
| Category | AI use |
| Site/Location | Main campus |
| Control Regulation · Control Number | ISO/IEC 42001:2023 · A.9.2 |
| Affected Assets | Coursework marks, misconduct records, AI-01 flags, staff-produced letters and materials |
| Owner | Deputy head (academic), as AI governance lead (the Owner's Manager is the headteacher) |
| Risk Source | People |
| ISO/IEC 42001 Annex C reference | C.3.3 Level of automation |
| Risk Scoring Method | Classic |
| Current Likelihood | High: teachers in the AI-02 pilot mark under time pressure and AI-06 scores show on every submission |
| Current Impact | Medium: decisions can be corrected on appeal, but a wrong mark or allegation still harms the learner in the meantime |
| Risk Assessment | The school says AI is advisory, but nothing shows the human check happens. Teachers in the AI-02 pilot could accept suggested bands without reading scripts, an AI-06 score could prompt a sanction without a conversation, and follow-up on AI-01 flags is not recorded anywhere. If a parent challenges a decision, the school cannot show that a person made it. |

SimpleRisk has no field for the Annex C reference. Put it in the risk's Additional Notes, or add it as a custom field if you have the Customization Extra.

## The mitigation plan

Planned on the risk's **Mitigation** tab, with A.9.2 attached in the Mitigation controls card so a failed test shows against this risk.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Planning Strategy | Mitigate |
| Planned Mitigation Date | End of the current term |
| Mitigation Effort | Considerable |
| Mitigation Cost | Your lowest cost range (staff time) |
| Mitigation Owner · Team | Deputy head (academic) · heads of department |
| Mitigation Percent | 35 |
| Current Solution | Generative AI acceptable use rules exist for AI-04. No written process for AI-01, AI-02 or AI-06 beyond the supplier defaults. |
| Security Requirements | A written use process for each AI system; a recorded teacher decision for every AI-02 mark; AI-06 cases handled only through the misconduct procedure; a log of actions on AI-01 flags; a challenge route for learners and parents. |
| Security Recommendations | Ask the AI-02 supplier to add a 'teacher reviewed' tick that cannot be set until the script has been opened. |
| Mitigation controls | A.9.2 Processes for responsible use of AI systems |

## The compliance test

Defined under **Compliance → Define Tests**, against the A.9.2 control.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Test Name | Termly responsible use check |
| Control Name | Processes for responsible use of AI systems (A.9.2) |
| Tester · Additional Stakeholders | Head of IT · data protection lead |
| Schedule · Test Frequency | Interval · 90 days |
| Audit Lead-In Days | 14 |
| Objective | Show that AI systems are used through their written processes and that human decisions are recorded. |
| Approximate Time | 3 hours |
| Tags | responsible use, human oversight, misconduct |

**Test Steps**

1. Confirm a current written use process exists for each AI system in use.
2. Pick 25 scripts marked with AI-02 this term and check each has a recorded teacher decision.
3. Pull every AI-06 case referred this term and check each followed the misconduct procedure steps.
4. Pick 15 AI-01 flags from this term and check the tutor action log.
5. Ask four AI-04 users to show a recent piece of AI-assisted work and explain how they checked it.

**Expected Results** (the pass criteria)

- Every AI system in use has a written process reviewed within the last 12 months.
- All 25 sampled scripts have a recorded teacher decision stating whether the band was changed.
- Every AI-06 case shows a learner conversation and other evidence before any outcome.
- At least 13 of the 15 sampled flags have a logged tutor action.
- All four AI-04 users describe a check consistent with the acceptable use rules.

Any missed criterion means **Fail**. A test that could not be run at all is **Inconclusive**.

**Evidence to upload on the audit**

- The set of written use processes.
- The AI-02 and AI-01 sample worksheets.
- Redacted AI-06 case files.
- Interview notes signed by the tester.

If the result is Fail, link the audit to the risk above so the failure shows on the risk register.

## Review cadence

| What | How often | Who | Where |
| --- | --- | --- | --- |
| Use process review | Once a year, or when a system changes | AI working group | Governance (control) |
| Responsible use check (the audit) | Every 90 days, raised 14 days ahead | Head of IT, with the data protection lead | Compliance → Manage Audits (Active Audits) |
| Risk management review | As the risk's Next Review Date sets it, at least each term | Headteacher | Risk Management → Perform Reviews |
| Human decision record | Each time AI output is used for a decision | Teachers and form tutors | Outside SimpleRisk (marks book, misconduct file, flag log) |

## Entering it in SimpleRisk

Follow the [eight steps in the README](../README.md#entering-an-example-in-simplerisk), using the tables above. For a portfolio, screenshot the control, the mitigation, the test and the first audit.
