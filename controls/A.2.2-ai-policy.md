# A.2.2 AI policy

*ISO/IEC 42001:2023 Annex A · A.2 Policies related to AI · worked example in SimpleRisk Core · part of [the example set](../README.md)*

## Why this control

- **Staff are already using AI.** Teachers draft worksheets with generative AI and the plagiarism checker shows an AI-writing score, so the school needs one agreed position before habits set.
- **Every other control points back to it.** Impact assessments, supplier checks and acceptable use rules all need a policy that says what the school will and won't use AI for.
- **Parents and learners deserve a clear answer.** A short public policy tells families how AI touches their children's learning and records.

## The control

In plain words, A.2.2 asks the organisation to write down, approve and share a policy for how it develops or uses AI systems, in line with its business strategy, its values and the legal requirements it faces. In SimpleRisk the control is entered under **Governance → Define Control Frameworks → Create Controls**.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Control Short Name | AI policy |
| Control Long Name | An approved AI policy sets what the school uses AI for and the limits it keeps |
| Control Number | A.2.2 |
| Control Description | The governing body approves an AI policy that sets the purposes AI may serve, the uses that are not allowed, who is accountable, how impacts are assessed, and how staff, learners and parents are told. |
| Supplemental Guidance | Keep it to two or three pages and link to the detailed rules (generative AI acceptable use, impact assessment process, supplier checks). Name the uses the school will not adopt, such as emotion recognition or AI making final decisions about learners. Publish a summary for parents. |
| Control Class · Phase · Family · Priority | Administrative · Govern · Policies related to AI · High |
| Mapped Control Frameworks | ISO/IEC 42001:2023, mapped by Add Mapping |
| Mitigation Percent | 30 |

**AI systems this example touches:** [AI-01 Learner progress early-warning analytics](../ai-systems/README.md#ai-01), [AI-02 AI marking and feedback assistant](../ai-systems/README.md#ai-02), [AI-03 Website enquiry chatbot](../ai-systems/README.md#ai-03), [AI-04 Staff generative AI assistant](../ai-systems/README.md#ai-04), [AI-05 Library reading recommender](../ai-systems/README.md#ai-05), [AI-06 AI-writing indicator in the plagiarism checker](../ai-systems/README.md#ai-06)

**Related:** ISO/IEC 27001:2022 5.2; A.5.1 · NIST AI RMF GOVERN 1 · ISO/IEC 23894:2023 5.4.2 ([crosswalk](../docs/framework-crosswalk.md))

## The linked AI risk

Entered under **Risk Management → Submit Risk**, with Classic scoring.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Subject | AI is used without agreed limits, so staff decide case by case |
| Category | AI governance |
| Site/Location | Main campus |
| Control Regulation · Control Number | ISO/IEC 42001:2023 · A.2.2 |
| Affected Assets | All AI systems in the inventory, learner records, the school's reputation |
| Owner | Deputy head (academic), as AI governance lead (the Owner's Manager is the headteacher) |
| Risk Source | People |
| ISO/IEC 42001 Annex C reference | C.2.1 Accountability |
| Risk Scoring Method | Classic |
| Current Likelihood | High: staff adopted AI tools before any policy existed and new tools appear each term |
| Current Impact | High: unmanaged use can expose learner data, produce unfair judgements about learners and damage trust with parents |
| Risk Assessment | Without an approved policy, staff choose AI tools and uses on their own judgement. Learner data may be pasted into public tools, AI outputs may decide things about learners with no human check, and the school cannot show parents or an auditor what it allows. |

SimpleRisk has no field for the Annex C reference. Put it in the risk's Additional Notes, or add it as a custom field if you have the Customization Extra.

## The mitigation plan

Planned on the risk's **Mitigation** tab, with A.2.2 attached in the Mitigation controls card so a failed test shows against this risk.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Planning Strategy | Mitigate |
| Planned Mitigation Date | End of the current term |
| Mitigation Effort | Minor |
| Mitigation Cost | Your lowest cost range (staff time) |
| Mitigation Owner · Team | Deputy head (academic) · AI working group |
| Mitigation Percent | 30 |
| Current Solution | No AI policy. A staff briefing last term asked people to 'be careful' with AI. |
| Security Requirements | A written AI policy approved by the governing body; named accountable roles; a list of allowed and not allowed uses; a link to the impact assessment process; a parent summary on the website; staff acknowledgement. |
| Security Recommendations | Review the policy at the same governors' meeting as the safeguarding and data protection policies so the three stay aligned. |
| Mitigation controls | A.2.2 AI policy |

## The compliance test

Defined under **Compliance → Define Tests**, against the A.2.2 control.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Test Name | Yearly AI policy check |
| Control Name | AI policy (A.2.2) |
| Tester · Additional Stakeholders | Head of IT · data protection lead |
| Schedule · Test Frequency | Interval · 365 days |
| Audit Lead-In Days | 30 |
| Objective | Show that the AI policy is approved, current, known to staff and matched by practice. |
| Approximate Time | 2 hours |
| Tags | ai policy, governance |

**Test Steps**

1. Open the AI policy and check the approval date, the approver and the next review date.
2. Compare the allowed and not allowed uses with the AI system inventory, and note any system in use that the policy does not cover.
3. Check the staff acknowledgement list against the current staff list.
4. Open the school website and confirm the parent summary is published and matches the policy version.
5. Interview five staff from different departments and ask them to name two things the policy does not allow.

**Expected Results** (the pass criteria)

- The policy was approved by the governing body within the last 12 months.
- Every system in the inventory falls under a use the policy allows, or is recorded as rejected.
- At least 95% of current staff have acknowledged the policy.
- The parent summary is published and matches the current version.
- At least four of the five staff interviewed name two not-allowed uses correctly.

Any missed criterion means **Fail**. A test that could not be run at all is **Inconclusive**.

**Evidence to upload on the audit**

- The approved policy with the governors' minute reference.
- The acknowledgement report, dated within the audit window.
- A screenshot of the parent summary page.
- Interview notes signed by the tester.

If the result is Fail, link the audit to the risk above so the failure shows on the risk register.

## Review cadence

| What | How often | Who | Where |
| --- | --- | --- | --- |
| Policy review | Once a year, or when a new kind of AI use is proposed | AI working group, approved by governors | Governance (control) and the governors' minutes |
| Policy check (the audit) | Every 365 days, raised 30 days ahead | Head of IT, with the data protection lead | Compliance → Manage Audits (Active Audits) |
| Risk management review | As the risk's Next Review Date sets it, at least each term | Headteacher | Risk Management → Perform Reviews |
| Staff acknowledgement | At induction and after each new version | Deputy head (academic) | Outside SimpleRisk (staff records) |

## Entering it in SimpleRisk

Follow the [eight steps in the README](../README.md#entering-an-example-in-simplerisk), using the tables above. For a portfolio, screenshot the control, the mitigation, the test and the first audit.
