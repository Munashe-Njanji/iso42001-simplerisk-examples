# A.2.3 Alignment with other organizational policies

*ISO/IEC 42001:2023 Annex A · A.2 Policies related to AI · worked example in SimpleRisk Core · part of [the example set](../README.md)*

## Why this control

- **AI touches policies the school already has.** Safeguarding, data protection, assessment, academic honesty and IT acceptable use all say something about how AI may be used, often without naming it.
- **Conflicting rules leave staff guessing.** If the assessment policy says nothing about AI marking while the AI policy allows a pilot, a teacher cannot tell which one to follow.
- **Inspectors and auditors read policies side by side.** A gap between the data protection policy and the AI policy is the first thing a reviewer will find.

## The control

In plain words, A.2.3 asks the organisation to work out where its other policies are affected by, or affect, its AI objectives and to keep those policies and the AI policy consistent. In SimpleRisk the control is entered under **Governance → Define Control Frameworks → Create Controls**.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Control Short Name | Alignment with other organizational policies |
| Control Long Name | The AI policy and the school's other policies are mapped and kept consistent |
| Control Number | A.2.3 |
| Control Description | The AI working group keeps a policy alignment map that lists each school policy touched by AI, the clause affected, any conflict found and the change agreed. Each affected policy carries a cross-reference to the AI policy. |
| Supplemental Guidance | Start with the five policies most often affected: safeguarding, data protection, assessment and marking, academic honesty, and IT acceptable use. Add a one-line AI clause to each rather than rewriting them. When any of these policies is reviewed, its owner checks the map first. |
| Control Class · Phase · Family · Priority | Administrative · Govern · Policies related to AI · Medium |
| Mapped Control Frameworks | ISO/IEC 42001:2023, mapped by Add Mapping |
| Mitigation Percent | 35 |

**AI systems this example touches:** [AI-01 Learner progress early-warning analytics](../ai-systems/README.md#ai-01), [AI-02 AI marking and feedback assistant](../ai-systems/README.md#ai-02), [AI-03 Website enquiry chatbot](../ai-systems/README.md#ai-03), [AI-04 Staff generative AI assistant](../ai-systems/README.md#ai-04), [AI-05 Library reading recommender](../ai-systems/README.md#ai-05), [AI-06 AI-writing indicator in the plagiarism checker](../ai-systems/README.md#ai-06)

**Related:** ISO/IEC 27001:2022 A.5.1 · NIST AI RMF GOVERN 1 · ISO/IEC 23894:2023 5.3 ([crosswalk](../docs/framework-crosswalk.md))

## The linked AI risk

Entered under **Risk Management → Submit Risk**, with Classic scoring.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Subject | School policies give conflicting directions on AI use |
| Category | AI governance |
| Site/Location | Main campus |
| Control Regulation · Control Number | ISO/IEC 42001:2023 · A.2.3 |
| Affected Assets | Safeguarding, data protection, assessment, academic honesty and IT acceptable use policies; staff decisions that rely on them |
| Owner | Deputy head (academic), as AI governance lead (the Owner's Manager is the headteacher) |
| Risk Source | Process |
| ISO/IEC 42001 Annex C reference | C.2.1 Accountability |
| Risk Scoring Method | Classic |
| Current Likelihood | Medium: the main policies were written before staff used AI and are reviewed on different cycles |
| Current Impact | Medium: a conflict causes inconsistent decisions, such as one department treating an AI-writing score as proof and another ignoring it |
| Risk Assessment | The academic honesty policy predates the AI-writing indicator and does not say how its score may be used. The data protection policy does not mention AI tools at all. Staff follow whichever policy they know best, so learners are treated differently across departments and the school cannot defend a decision if a parent challenges it. |

SimpleRisk has no field for the Annex C reference. Put it in the risk's Additional Notes, or add it as a custom field if you have the Customization Extra.

## The mitigation plan

Planned on the risk's **Mitigation** tab, with A.2.3 attached in the Mitigation controls card so a failed test shows against this risk.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Planning Strategy | Mitigate |
| Planned Mitigation Date | End of the current term |
| Mitigation Effort | Minor |
| Mitigation Cost | Your lowest cost range (staff time) |
| Mitigation Owner · Team | Deputy head (academic) · policy owners |
| Mitigation Percent | 35 |
| Current Solution | No alignment map. The academic honesty and assessment policies say nothing about AI. |
| Security Requirements | A policy alignment map; an AI clause or cross-reference in each affected policy; a rule that policy owners check the map at each review; conflicts logged and closed with a date. |
| Security Recommendations | Give the academic honesty policy priority, because the AI-writing indicator (AI-06) is already in use and is the most likely source of a complaint. |
| Mitigation controls | A.2.3 Alignment with other organizational policies |

## The compliance test

Defined under **Compliance → Define Tests**, against the A.2.3 control.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Test Name | Policy alignment check |
| Control Name | Alignment with other organizational policies (A.2.3) |
| Tester · Additional Stakeholders | Data protection lead · a head of department |
| Schedule · Test Frequency | Interval · 365 days |
| Audit Lead-In Days | 30 |
| Objective | Show that every policy affected by AI is identified, cross-referenced and free of conflict with the AI policy. |
| Approximate Time | 3 hours |
| Tags | ai policy, alignment, governance |

**Test Steps**

1. Open the policy alignment map and list the policies it marks as affected by AI.
2. Compare that list with the school's full policy register and note any policy that mentions marking, data, devices or conduct but is missing from the map.
3. Open each affected policy and check it contains an AI clause or a cross-reference to the current AI policy version.
4. Read the AI clause in the academic honesty and assessment policies against the AI policy and note any direction that contradicts it.
5. Check the conflict log and confirm each conflict raised in the last 12 months has a resolution and a closure date.

**Expected Results** (the pass criteria)

- Every policy in the register that deals with marking, data, devices or conduct appears on the map.
- 100% of affected policies carry an AI clause or cross-reference to the current AI policy version.
- No contradiction is found between the AI policy and the academic honesty or assessment policy.
- Every conflict logged in the last 12 months is closed, or open for less than 60 days with an owner.

Any missed criterion means **Fail**. A test that could not be run at all is **Inconclusive**.

**Evidence to upload on the audit**

- The policy alignment map with its last update date.
- Extracts of the AI clause from each affected policy.
- The conflict log, exported within the audit window.

If the result is Fail, link the audit to the risk above so the failure shows on the risk register.

## Review cadence

| What | How often | Who | Where |
| --- | --- | --- | --- |
| Alignment map update | When any affected policy or the AI policy changes | AI working group | Governance (control) and the policy register |
| Alignment check (the audit) | Every 365 days, raised 30 days ahead | Data protection lead, with a head of department | Compliance → Manage Audits (Active Audits) |
| Risk management review | As the risk's Next Review Date sets it, at least each term | Headteacher | Risk Management → Perform Reviews |
| Policy owner check | At each scheduled review of an affected policy | The policy's owner | Outside SimpleRisk (policy review sheet) |

## Entering it in SimpleRisk

Follow the [eight steps in the README](../README.md#entering-an-example-in-simplerisk), using the tables above. For a portfolio, screenshot the control, the mitigation, the test and the first audit.
