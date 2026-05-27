# A.5.5 Assessing societal impacts of AI systems

*ISO/IEC 42001:2023 Annex A · A.5 Assessing impacts of AI systems · worked example in SimpleRisk Core · part of [the example set](../README.md)*

## Why this control

- **Schools shape habits beyond their walls.** How the school uses AI teaches learners and families what is normal, for better or worse.
- **Access is not equal.** Families without reliable internet or devices may be disadvantaged if AI tools become part of homework or admissions.
- **Some effects build slowly.** Heavy reliance on AI feedback could weaken learners' own writing skills over years, which no single term's data would show.

## The control

In plain words, A.5.5 asks the organisation to assess and record the possible effects of its AI systems on society more widely, such as on education, the environment, access and trust. In SimpleRisk the control is entered under **Governance → Define Control Frameworks → Create Controls**.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Control Short Name | Assessing societal impacts of AI systems |
| Control Long Name | Wider effects of the school's AI use on learning, access, the environment and trust are assessed each year |
| Control Number | A.5.5 |
| Control Description | Each full impact assessment includes a short section on wider effects: learning and skills, unequal access among families, environmental cost, normalising surveillance, and trust in the school. Once a year the AI working group reviews these effects across all systems together and reports to governors. |
| Supplemental Guidance | Keep it proportionate. Ask the same five questions for each system and answer in a few lines. Use what the school can observe: writing quality samples, the share of families using the chatbot versus the office, device and internet access from the annual parent survey. Note that AI-07 was rejected partly because normalising facial recognition for children was judged a wider harm. |
| Control Class · Phase · Family · Priority | Administrative · Measure · Assessing impacts of AI systems · Low |
| Mapped Control Frameworks | ISO/IEC 42001:2023, mapped by Add Mapping |
| Mitigation Percent | 20 |

**AI systems this example touches:** [AI-02 AI marking and feedback assistant](../ai-systems/README.md#ai-02), [AI-03 Website enquiry chatbot](../ai-systems/README.md#ai-03), [AI-04 Staff generative AI assistant](../ai-systems/README.md#ai-04), [AI-07 Facial recognition attendance (proposed)](../ai-systems/README.md#ai-07)

**Related:** ISO/IEC 27001:2022 None · NIST AI RMF MAP 5 · ISO/IEC 23894:2023 6.4.2; 6.4.3 ([crosswalk](../docs/framework-crosswalk.md))

## The linked AI risk

Entered under **Risk Management → Submit Risk**, with Classic scoring.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Subject | The school's AI use has wider effects on learning, access and the environment that are never considered |
| Category | AI impact |
| Site/Location | Main campus |
| Control Regulation · Control Number | ISO/IEC 42001:2023 · A.5.5 |
| Affected Assets | Learners' long-term skills, families with limited internet access, the school's standing in the community |
| Owner | Headteacher (the Owner's Manager is the chair of the governing body) |
| Risk Source | External |
| ISO/IEC 42001 Annex C reference | C.2.4 Environmental impact |
| Risk Scoring Method | Classic |
| Current Likelihood | Low: the school's AI use is limited and mostly advisory, so wide effects build slowly |
| Current Impact | Medium: unequal access or weaker writing skills would affect learners' futures and the school's reputation over several years |
| Risk Assessment | Impact assessments look at the learners directly affected but not at wider effects. Staff use generative AI daily with no thought for its energy and water use. The chatbot is easier for connected families than for those who phone or visit, and there is no check that the office still serves the rest equally. None of this is urgent, but none of it is being watched. |

SimpleRisk has no field for the Annex C reference. Put it in the risk's Additional Notes, or add it as a custom field if you have the Customization Extra.

## The mitigation plan

Planned on the risk's **Mitigation** tab, with A.5.5 attached in the Mitigation controls card so a failed test shows against this risk.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Planning Strategy | Mitigate |
| Planned Mitigation Date | End of the current term |
| Mitigation Effort | Minor |
| Mitigation Cost | Your lowest cost range (staff time) |
| Mitigation Owner · Team | Headteacher · AI working group |
| Mitigation Percent | 20 |
| Current Solution | Societal effects mentioned only in the AI-07 assessment. |
| Security Requirements | A wider effects section in every full impact assessment; five standard questions; a yearly cross-system review by the AI working group; a short report to governors; access questions added to the annual parent survey. |
| Security Recommendations | Ask staff to prefer smaller or non-AI tools for simple tasks, and record this in the generative AI acceptable use rules. |
| Mitigation controls | A.5.5 Assessing societal impacts of AI systems |

## The compliance test

Defined under **Compliance → Define Tests**, against the A.5.5 control.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Test Name | Yearly wider effects review |
| Control Name | Assessing societal impacts of AI systems (A.5.5) |
| Tester · Additional Stakeholders | Deputy head (academic) · librarian |
| Schedule · Test Frequency | Interval · 365 days |
| Audit Lead-In Days | 30 |
| Objective | Show that wider effects are assessed for each system and reviewed together each year, with findings reported to governors. |
| Approximate Time | 2 hours |
| Tags | societal impact, environment, access |

**Test Steps**

1. Open each full impact assessment and check it contains a wider effects section answering the five standard questions.
2. Open the yearly cross-system review and check it covers every system in the inventory.
3. Check the annual parent survey results for device and internet access and confirm the review uses them.
4. Compare a sample of five Form 4 essays from this year with five from before AI-02 was piloted, using the department rubric, and record the result in the review.
5. Check the governors' minutes for the date the review was reported.

**Expected Results** (the pass criteria)

- 100% of full assessments include a wider effects section with all five questions answered.
- The yearly review covers every system in the inventory.
- The review cites the latest parent survey access figures.
- The essay comparison is recorded with a conclusion.
- The review was reported to governors within the last 12 months.

Any missed criterion means **Fail**. A test that could not be run at all is **Inconclusive**.

**Evidence to upload on the audit**

- The yearly wider effects review.
- Parent survey access figures.
- The essay comparison record with names removed.
- The governors' minute reference.

If the result is Fail, link the audit to the risk above so the failure shows on the risk register.

## Review cadence

| What | How often | Who | Where |
| --- | --- | --- | --- |
| Wider effects section | In each full impact assessment and its review | System owner, with the AI working group | Governance (control) and the IA record |
| Wider effects review (the audit) | Every 365 days, raised 30 days ahead | Deputy head (academic), with the librarian | Compliance → Manage Audits (Active Audits) |
| Report to governors | Once a year | Headteacher | Outside SimpleRisk (governors' minutes) |
| Risk management review | As the risk's Next Review Date sets it, at least once a year | Chair of the governing body | Risk Management → Perform Reviews |

## Entering it in SimpleRisk

Follow the [eight steps in the README](../README.md#entering-an-example-in-simplerisk), using the tables above. For a portfolio, screenshot the control, the mitigation, the test and the first audit.
