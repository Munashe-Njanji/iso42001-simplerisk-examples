# A.6.2.7 AI system technical documentation

*ISO/IEC 42001:2023 Annex A · A.6 AI system life cycle · worked example in SimpleRisk Core · part of [the example set](../README.md)*

## Why this control

- **Different people need different answers.** Teachers need to know what an AI-06 score means and does not mean; governors and auditors need to know how a system was tested and what its limits are.
- **The regulator may ask.** Under SI 155 of 2024 the school is a licensed data controller, and a clear technical file for each system makes it easier to answer questions about processing.
- **Supplier documents are often scattered.** Contracts, release notes and product guides sit in emails, so nobody can find the stated limits of a product when it matters.

## The control

In plain words, A.6.2.7 asks the organisation to decide what technical information each group of interested parties needs about an AI system, and to provide that information in a suitable form. In SimpleRisk the control is entered under **Governance → Define Control Frameworks → Create Controls**.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Control Short Name | AI system technical documentation |
| Control Long Name | Each AI system has a technical file suited to its users, governors and auditors, kept in one place |
| Control Number | A.6.2.7 |
| Control Description | For each AI system, the system owner keeps a technical file covering intended purpose, how it works in outline, inputs and outputs, performance and known limits, test results, human oversight steps, maintenance and contacts. A short user guide is drawn from it for staff, and a summary for governors. |
| Supplemental Guidance | Use the same headings for every system so files can be compared. For supplier systems, collect the supplier's product documentation and add the school's own settings and test results. For AI-05, draw from the design record (A.6.2.3). Keep the files in one shared folder with a version history. |
| Control Class · Phase · Family · Priority | Administrative · Map · AI system life cycle · Low |
| Mapped Control Frameworks | ISO/IEC 42001:2023, mapped by Add Mapping |
| Mitigation Percent | 35 |

**AI systems this example touches:** [AI-01 Learner progress early-warning analytics](../ai-systems/README.md#ai-01), [AI-02 AI marking and feedback assistant](../ai-systems/README.md#ai-02), [AI-03 Website enquiry chatbot](../ai-systems/README.md#ai-03), [AI-04 Staff generative AI assistant](../ai-systems/README.md#ai-04), [AI-05 Library reading recommender](../ai-systems/README.md#ai-05), [AI-06 AI-writing indicator in the plagiarism checker](../ai-systems/README.md#ai-06)

**Related:** ISO/IEC 27001:2022 A.5.37 · NIST AI RMF MAP 2; GOVERN 1 · ISO/IEC 23894:2023 6.7 ([crosswalk](../docs/framework-crosswalk.md))

## The linked AI risk

Entered under **Risk Management → Submit Risk**, with Classic scoring.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Subject | Staff, governors and auditors cannot find accurate technical information about the AI systems in use |
| Category | AI transparency |
| Site/Location | Main campus |
| Control Regulation · Control Number | ISO/IEC 42001:2023 · A.6.2.7 |
| Affected Assets | All AI systems in the inventory, supplier documentation, staff user guides |
| Owner | Head of IT (the Owner's Manager is the deputy head (academic)) |
| Risk Source | Process |
| ISO/IEC 42001 Annex C reference | C.2.11 Transparency and explainability |
| Risk Scoring Method | Classic |
| Current Likelihood | Medium: supplier documents exist but are spread across email and supplier portals, and AI-05 has none yet |
| Current Impact | Low: missing documents slow reviews and answers to parents, but teachers already make the final decisions and the systems can be paused |
| Risk Assessment | When a teacher needs to know what an AI-06 score of 70% means, or an auditor asks for the limits of AI-01, nobody can find a reliable answer quickly. Staff may rely on what they remember from a supplier demonstration. The school appears less in control of its AI than it is, and questions from parents or the regulator take days to answer. |

SimpleRisk has no field for the Annex C reference. Put it in the risk's Additional Notes, or add it as a custom field if you have the Customization Extra.

## The mitigation plan

Planned on the risk's **Mitigation** tab, with A.6.2.7 attached in the Mitigation controls card so a failed test shows against this risk.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Planning Strategy | Mitigate |
| Planned Mitigation Date | End of the current term |
| Mitigation Effort | Minor |
| Mitigation Cost | Your lowest cost range (staff time) |
| Mitigation Owner · Team | Head of IT · system owners |
| Mitigation Percent | 35 |
| Current Solution | Supplier guides are held in individual email accounts. A one-page staff note exists for AI-06. |
| Security Requirements | A technical file template; a completed file for each system in the inventory; a staff user guide for each system staff use; a governors' summary; one shared folder with version history; files updated after each major change. |
| Security Recommendations | Write the staff user guides first, starting with AI-06 and AI-02, as these are where misreading an output does the most harm. |
| Mitigation controls | A.6.2.7 AI system technical documentation |

## The compliance test

Defined under **Compliance → Define Tests**, against the A.6.2.7 control.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Test Name | Technical documentation check |
| Control Name | AI system technical documentation (A.6.2.7) |
| Tester · Additional Stakeholders | Deputy head (academic) · librarian |
| Schedule · Test Frequency | Interval · 365 days |
| Audit Lead-In Days | 30 |
| Objective | Show that every AI system has a complete, current technical file and that staff can use the user guides. |
| Approximate Time | 3 hours |
| Tags | ai documentation, transparency |

**Test Steps**

1. Compare the AI system inventory with the shared technical file folder and list any system without a file.
2. Open three technical files and check each covers all template headings.
3. Compare the last updated date of each sampled file with the date of the system's last major change.
4. Check that a staff user guide exists for each system staff use, and a governors' summary for the year.
5. Ask three teachers to use the AI-06 user guide to explain what an indicator score does and does not show.

**Expected Results** (the pass criteria)

- Every system in the inventory has a technical file.
- All three sampled files cover every template heading.
- Each sampled file was updated on or after the system's last major change.
- A user guide exists for every staff-facing system, and a governors' summary is dated this school year.
- All three teachers state that the score is not evidence of misconduct on its own.

Any missed criterion means **Fail**. A test that could not be run at all is **Inconclusive**.

**Evidence to upload on the audit**

- A listing of the technical file folder with dates.
- The three sampled technical files.
- Tester notes from the teacher conversations.

If the result is Fail, link the audit to the risk above so the failure shows on the risk register.

## Review cadence

| What | How often | Who | Where |
| --- | --- | --- | --- |
| Technical file update | After each major change or supplier version | System owner | Outside SimpleRisk (shared folder) |
| Documentation check (the audit) | Every 365 days, raised 30 days ahead | Deputy head (academic), with the librarian | Compliance → Manage Audits (Active Audits) |
| Risk management review | As the risk's Next Review Date sets it, at least each term | Deputy head (academic) | Risk Management → Perform Reviews |
| Governors' summary | Once a year | Head of IT to the governing body | Governance (control) and the governors' minutes |

## Entering it in SimpleRisk

Follow the [eight steps in the README](../README.md#entering-an-example-in-simplerisk), using the tables above. For a portfolio, screenshot the control, the mitigation, the test and the first audit.
