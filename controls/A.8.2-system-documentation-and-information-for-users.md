# A.8.2 System documentation and information for users

*ISO/IEC 42001:2023 Annex A · A.8 Information for interested parties of AI systems · worked example in SimpleRisk Core · part of [the example set](../README.md)*

## Why this control

- **An indicator can look like a verdict.** Teachers see a percentage from the AI-writing indicator (AI-06) and may read it as proof of cheating unless they are told what it can and cannot show.
- **Tutors need to know what a flag means.** AI-01 flags come with no explanation on the supplier screen, so the school must tell tutors what goes into a flag and what to do next.
- **Learners and the public use AI too.** Form 1 and 2 learners will see AI-05 suggestions, and website visitors talk to the enquiry chatbot (AI-03), so both need short, plain notices.

## The control

In plain words, A.8.2 asks the organisation to give users of its AI systems the information they need, such as what the system does, its limits and how to use and read its output. In SimpleRisk the control is entered under **Governance → Define Control Frameworks → Create Controls**.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Control Short Name | System documentation and information for users |
| Control Long Name | Every AI system has a short user guide that states its purpose, limits and how to read its output |
| Control Number | A.8.2 |
| Control Description | For each AI system in use, the AI governance lead publishes a one-page user guide covering what it does, the data it uses, known limits and error rates, how to read the output, the human check required and who to contact. Learner and public-facing systems also show a short notice at the point of use. |
| Supplemental Guidance | Write for a busy teacher, not an expert. For AI-06, state plainly that the score is never sole evidence of misconduct and give the steps of the misconduct procedure. For AI-01, list the inputs and say a flag starts a conversation and nothing more. For AI-03, show 'You are talking to an automated assistant' before the first answer. Use supplier documentation as a source but rewrite it for the school. |
| Control Class · Phase · Family · Priority | Administrative · Manage · Information for interested parties of AI systems · High |
| Mapped Control Frameworks | ISO/IEC 42001:2023, mapped by Add Mapping |
| Mitigation Percent | 30 |

**AI systems this example touches:** [AI-01 Learner progress early-warning analytics](../ai-systems/README.md#ai-01), [AI-02 AI marking and feedback assistant](../ai-systems/README.md#ai-02), [AI-03 Website enquiry chatbot](../ai-systems/README.md#ai-03), [AI-04 Staff generative AI assistant](../ai-systems/README.md#ai-04), [AI-05 Library reading recommender](../ai-systems/README.md#ai-05), [AI-06 AI-writing indicator in the plagiarism checker](../ai-systems/README.md#ai-06)

**Related:** ISO/IEC 27001:2022 A.5.37 · NIST AI RMF MEASURE 2; GOVERN 4 · ISO/IEC 23894:2023 6.2 ([crosswalk](../docs/framework-crosswalk.md))

## The linked AI risk

Entered under **Risk Management → Submit Risk**, with Classic scoring.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Subject | Users misread AI output because nobody told them its limits |
| Category | AI transparency |
| Site/Location | Main campus |
| Control Regulation · Control Number | ISO/IEC 42001:2023 · A.8.2 |
| Affected Assets | AI-01 flags, AI-02 suggested marks, AI-06 scores, AI-03 answers, learner records |
| Owner | Deputy head (academic), as AI governance lead (the Owner's Manager is the headteacher) |
| Risk Source | People |
| ISO/IEC 42001 Annex C reference | C.2.2 AI expertise |
| Risk Scoring Method | Classic |
| Current Likelihood | High: most staff have had no training on any of the AI tools and rely on the supplier screens |
| Current Impact | High: a teacher treating an AI-06 score as proof could wrongly accuse a learner of misconduct |
| Risk Assessment | Teachers and tutors use AI-01, AI-02 and AI-06 with only the supplier screens to guide them. Without school guidance, an AI-writing score can be treated as proof, a suggested mark can be accepted without reading the script, and a flag can be read as a judgement on a learner. Learners and website visitors may not know they are dealing with AI at all. |

SimpleRisk has no field for the Annex C reference. Put it in the risk's Additional Notes, or add it as a custom field if you have the Customization Extra.

## The mitigation plan

Planned on the risk's **Mitigation** tab, with A.8.2 attached in the Mitigation controls card so a failed test shows against this risk.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Planning Strategy | Mitigate |
| Planned Mitigation Date | End of the current term |
| Mitigation Effort | Minor |
| Mitigation Cost | Your lowest cost range (staff time) |
| Mitigation Owner · Team | Deputy head (academic) · Head of IT |
| Mitigation Percent | 30 |
| Current Solution | Supplier help pages only. A staff email in the first term said the AI-writing score 'is not perfect'. |
| Security Requirements | A one-page user guide for each AI system in use; point-of-use notices for AI-03 and AI-05; guides linked from the staff intranet; a review when a supplier changes the system; a record of which staff have read each guide. |
| Security Recommendations | Add a five-minute walk-through of the relevant guide to each department's first meeting of the year. |
| Mitigation controls | A.8.2 System documentation and information for users |

## The compliance test

Defined under **Compliance → Define Tests**, against the A.8.2 control.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Test Name | Yearly AI user information check |
| Control Name | System documentation and information for users (A.8.2) |
| Tester · Additional Stakeholders | Head of IT · data protection lead |
| Schedule · Test Frequency | Interval · 365 days |
| Audit Lead-In Days | 30 |
| Objective | Show that every AI system in use has a current user guide, that point-of-use notices are in place, and that users understand the key limits. |
| Approximate Time | 3 hours |
| Tags | user documentation, transparency, ai literacy |

**Test Steps**

1. List the AI systems in use and confirm a user guide exists for each, with a version date.
2. Compare each guide's description of inputs and limits with the latest supplier release notes or the AI-05 design record.
3. Open the website chatbot and the library catalogue and check the AI notice appears before the first answer or suggestion.
4. Check the read record for each guide against the list of staff who use that system.
5. Ask six teachers who use AI-06 or AI-01 what the output can and cannot be used for.

**Expected Results** (the pass criteria)

- Every AI system in use has a user guide reviewed within the last 12 months.
- No guide contradicts the current supplier release notes or the AI-05 design record.
- The AI notice shows on AI-03 and AI-05 before any output.
- At least 90% of staff who use each system have a read record for its guide.
- At least five of the six teachers state that the output is advisory and needs a human check.

Any missed criterion means **Fail**. A test that could not be run at all is **Inconclusive**.

**Evidence to upload on the audit**

- The set of current user guides with version dates.
- Screenshots of the AI-03 and AI-05 notices.
- The read record report.
- Interview notes signed by the tester.

If the result is Fail, link the audit to the risk above so the failure shows on the risk register.

## Review cadence

| What | How often | Who | Where |
| --- | --- | --- | --- |
| User guide update | When a system is adopted or a supplier changes it | Deputy head (academic) with the Head of IT | Outside SimpleRisk (staff intranet) |
| User information check (the audit) | Every 365 days, raised 30 days ahead | Head of IT, with the data protection lead | Compliance → Manage Audits (Active Audits) |
| Risk management review | As the risk's Next Review Date sets it, at least each term | Headteacher | Risk Management → Perform Reviews |
| Staff walk-through | First department meeting of each year | Heads of department | Outside SimpleRisk (department minutes) |

## Entering it in SimpleRisk

Follow the [eight steps in the README](../README.md#entering-an-example-in-simplerisk), using the tables above. For a portfolio, screenshot the control, the mitigation, the test and the first audit.
