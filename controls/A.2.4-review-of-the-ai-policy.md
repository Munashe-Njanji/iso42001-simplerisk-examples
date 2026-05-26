# A.2.4 Review of the AI policy

*ISO/IEC 42001:2023 Annex A · A.2 Policies related to AI · worked example in SimpleRisk Core · part of [the example set](../README.md)*

## Why this control

- **AI changes faster than a yearly cycle.** A supplier can add a new AI feature to a tool the school already pays for in the middle of a term.
- **Some events must trigger an early review.** A new kind of AI use, a serious incident or a change in data protection rules should not wait for next year's governors' meeting.
- **A stale policy loses authority.** Staff stop reading a policy that still describes last year's tools.

## The control

In plain words, A.2.4 asks the organisation to review its AI policy at planned intervals, and sooner when something changes, so it stays suitable, adequate and effective. In SimpleRisk the control is entered under **Governance → Define Control Frameworks → Create Controls**.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Control Short Name | Review of the AI policy |
| Control Long Name | The AI policy is reviewed on a schedule and whenever a defined trigger occurs |
| Control Number | A.2.4 |
| Control Description | The AI working group reviews the AI policy once a year and also within 30 days of any listed trigger: a new kind of AI use, an AI incident, a supplier adding AI to an existing tool, a change in law or regulator guidance, or an audit finding. Each review is recorded with its inputs and outcome. |
| Supplemental Guidance | Keep a short trigger log that the Head of IT and the data protection lead can add to at any time. At each termly working group meeting, check the log. A review that finds no change still needs a record saying so. |
| Control Class · Phase · Family · Priority | Administrative · Govern · Policies related to AI · Medium |
| Mapped Control Frameworks | ISO/IEC 42001:2023, mapped by Add Mapping |
| Mitigation Percent | 40 |

**AI systems this example touches:** [AI-02 AI marking and feedback assistant](../ai-systems/README.md#ai-02), [AI-04 Staff generative AI assistant](../ai-systems/README.md#ai-04), [AI-06 AI-writing indicator in the plagiarism checker](../ai-systems/README.md#ai-06), [AI-07 Facial recognition attendance (proposed)](../ai-systems/README.md#ai-07)

**Related:** ISO/IEC 27001:2022 A.5.1; 9.3 · NIST AI RMF GOVERN 1 · ISO/IEC 23894:2023 5.6; 5.7 ([crosswalk](../docs/framework-crosswalk.md))

## The linked AI risk

Entered under **Risk Management → Submit Risk**, with Classic scoring.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Subject | The AI policy falls behind the tools and uses actually in place |
| Category | AI governance |
| Site/Location | Main campus |
| Control Regulation · Control Number | ISO/IEC 42001:2023 · A.2.4 |
| Affected Assets | The AI policy, the AI system inventory, staff and parent trust in published rules |
| Owner | Deputy head (academic), as AI governance lead (the Owner's Manager is the headteacher) |
| Risk Source | Process |
| ISO/IEC 42001 Annex C reference | C.3.1 Complexity of environment |
| Risk Scoring Method | Classic |
| Current Likelihood | Medium: two suppliers added AI features to existing tools in the last year without notice |
| Current Impact | Medium: a feature used outside the policy can process learner data in ways parents were not told about |
| Risk Assessment | The policy is only reviewed at the yearly governors' cycle. When the learning platform switched on its AI-writing indicator mid-year, the policy said nothing about it for seven months. Without trigger-based review, new AI uses run unmanaged until the next scheduled date. |

SimpleRisk has no field for the Annex C reference. Put it in the risk's Additional Notes, or add it as a custom field if you have the Customization Extra.

## The mitigation plan

Planned on the risk's **Mitigation** tab, with A.2.4 attached in the Mitigation controls card so a failed test shows against this risk.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Planning Strategy | Mitigate |
| Planned Mitigation Date | End of the current term |
| Mitigation Effort | Trivial |
| Mitigation Cost | Your lowest cost range (staff time) |
| Mitigation Owner · Team | Deputy head (academic) · AI working group |
| Mitigation Percent | 40 |
| Current Solution | Yearly review only. No list of triggers and no record of what was considered. |
| Security Requirements | A list of review triggers in the policy; a trigger log; reviews held within 30 days of a trigger; a review record with inputs, decision and next date for every review. |
| Security Recommendations | Ask suppliers in contract renewals to give notice before adding AI features, so the trigger log is fed early. |
| Mitigation controls | A.2.4 Review of the AI policy |

## The compliance test

Defined under **Compliance → Define Tests**, against the A.2.4 control.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Test Name | Termly AI policy review trigger check |
| Control Name | Review of the AI policy (A.2.4) |
| Tester · Additional Stakeholders | Data protection lead |
| Schedule · Test Frequency | Interval · 90 days |
| Audit Lead-In Days | 14 |
| Objective | Show that triggers are logged and that each one led to a recorded policy review within 30 days. |
| Approximate Time | 1 hour |
| Tags | ai policy, review, triggers |

**Test Steps**

1. Open the trigger log and list every entry dated in the last 90 days.
2. For each entry, find the matching review record and note the number of days between the trigger and the review.
3. Check the supplier notices and incident register for the same period and note any event that should have been logged but was not.
4. Open the latest review record and confirm it lists its inputs, the decision and a next review date.
5. Confirm the date of the last full yearly review is within the past 12 months.

**Expected Results** (the pass criteria)

- Every trigger logged in the period has a review record dated within 30 days.
- No supplier AI feature notice or AI incident in the period is missing from the trigger log.
- The latest review record lists inputs, decision and next review date.
- The last full yearly review is dated within the past 12 months.

Any missed criterion means **Fail**. A test that could not be run at all is **Inconclusive**.

**Evidence to upload on the audit**

- The trigger log, exported within the audit window.
- Review records for the period with working group minute references.
- The incident register extract for the same period.

If the result is Fail, link the audit to the risk above so the failure shows on the risk register.

## Review cadence

| What | How often | Who | Where |
| --- | --- | --- | --- |
| Full policy review | Once a year at the governors' policy meeting | AI working group, approved by governors | Governance (control) and the governors' minutes |
| Trigger check (the audit) | Every 90 days, raised 14 days ahead | Data protection lead | Compliance → Manage Audits (Active Audits) |
| Triggered review | Within 30 days of a logged trigger | AI working group | Governance (control) document update |
| Risk management review | As the risk's Next Review Date sets it, at least each term | Headteacher | Risk Management → Perform Reviews |

## Entering it in SimpleRisk

Follow the [eight steps in the README](../README.md#entering-an-example-in-simplerisk), using the tables above. For a portfolio, screenshot the control, the mitigation, the test and the first audit.
