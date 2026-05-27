# A.4.4 Tooling resources

*ISO/IEC 42001:2023 Annex A · A.4 Resources for AI systems · worked example in SimpleRisk Core · part of [the example set](../README.md)*

## Why this control

- **The in-house recommender depends on open-source tools.** If the library versions are not recorded, the model cannot be rebuilt the same way next year.
- **Supplier consoles are tools too.** The chatbot's admin panel and the marking assistant's settings page control how those systems behave and who can change them.
- **Unrecorded tools become unsupported tools.** A notebook on one person's laptop is a single point of failure.

## The control

In plain words, A.4.4 asks the organisation to record the tools it uses to build, run and manage its AI systems, such as libraries, development environments and evaluation tools. In SimpleRisk the control is entered under **Governance → Define Control Frameworks → Create Controls**.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Control Short Name | Tooling resources |
| Control Long Name | The tools used to build, configure and evaluate AI systems are recorded and version-controlled |
| Control Number | A.4.4 |
| Control Description | A tooling list records, for AI-05, the programming language, libraries with pinned versions, the code repository, the development environment and the evaluation scripts; and, for supplier systems, the admin consoles and configuration settings the school controls, with who has access. Changes to tools go through the code repository or a change note. |
| Supplemental Guidance | Keep a requirements file with exact versions in the AI-05 repository and treat it as the tooling record for that system. For supplier systems, a short note per system of the admin console, the settings that matter and the named admins is enough. Check open-source licences once when a library is added. |
| Control Class · Phase · Family · Priority | Technical · Map · Resources for AI systems · Low |
| Mapped Control Frameworks | ISO/IEC 42001:2023, mapped by Add Mapping |
| Mitigation Percent | 40 |

**AI systems this example touches:** [AI-05 Library reading recommender](../ai-systems/README.md#ai-05), [AI-02 AI marking and feedback assistant](../ai-systems/README.md#ai-02), [AI-03 Website enquiry chatbot](../ai-systems/README.md#ai-03)

**Related:** ISO/IEC 27001:2022 A.5.9; A.8.19 · NIST AI RMF MAP 2 · ISO/IEC 23894:2023 5.4.4 ([crosswalk](../docs/framework-crosswalk.md))

## The linked AI risk

Entered under **Risk Management → Submit Risk**, with Classic scoring.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Subject | AI tools and settings are undocumented, so systems cannot be rebuilt or safely changed |
| Category | AI operations |
| Site/Location | Main campus |
| Control Regulation · Control Number | ISO/IEC 42001:2023 · A.4.4 |
| Affected Assets | The library reading recommender's code and model, supplier admin consoles, configuration settings |
| Owner | Head of IT (the Owner's Manager is the deputy head (academic)) |
| Risk Source | System |
| ISO/IEC 42001 Annex C reference | C.2.6 Maintainability |
| Risk Scoring Method | Classic |
| Current Likelihood | Medium: the recommender was built quickly by one person and the chatbot settings were set up by the supplier |
| Current Impact | Low: the systems affected are low-risk or information-only, so a failure is an inconvenience rather than a harm |
| Risk Assessment | The recommender's code is in a repository, but library versions are not pinned and the evaluation notebook sits on the developer's laptop. The chatbot's allowed topics were configured by the supplier and the school has no record of them. A library update or a staff change could break the recommender or let the chatbot answer questions it should hand over. |

SimpleRisk has no field for the Annex C reference. Put it in the risk's Additional Notes, or add it as a custom field if you have the Customization Extra.

## The mitigation plan

Planned on the risk's **Mitigation** tab, with A.4.4 attached in the Mitigation controls card so a failed test shows against this risk.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Planning Strategy | Mitigate |
| Planned Mitigation Date | End of the current term |
| Mitigation Effort | Minor |
| Mitigation Cost | Your lowest cost range (staff time) |
| Mitigation Owner · Team | Head of IT |
| Mitigation Percent | 40 |
| Current Solution | Code in a repository; versions unpinned; supplier settings unrecorded. |
| Security Requirements | Pinned library versions for AI-05; evaluation scripts in the repository; a tooling note for each supplier system listing console, key settings and admins; licence check for each new library; changes through the repository or a change note. |
| Security Recommendations | Rebuild the recommender from the repository on a clean machine once a year to prove the tooling record is complete. |
| Mitigation controls | A.4.4 Tooling resources |

## The compliance test

Defined under **Compliance → Define Tests**, against the A.4.4 control.

| Field in SimpleRisk | Entry for this example |
| --- | --- |
| Test Name | AI tooling record check |
| Control Name | Tooling resources (A.4.4) |
| Tester · Additional Stakeholders | Head of IT · librarian |
| Schedule · Test Frequency | Interval · 365 days |
| Audit Lead-In Days | 30 |
| Objective | Show that AI tooling is recorded well enough to rebuild the in-house model and to know who controls supplier settings. |
| Approximate Time | 3 hours |
| Tags | ai tooling, maintainability |

**Test Steps**

1. Open the AI-05 repository and check that every library is pinned to an exact version and that the evaluation scripts are committed.
2. Rebuild the recommender on a clean machine from the repository alone and run the evaluation script.
3. Compare the rebuilt model's evaluation score with the score recorded at the last release.
4. Open the tooling note for AI-02 and AI-03 and compare the listed key settings and admins with the live admin consoles.
5. Check the licence record for each library added in the last 12 months.

**Expected Results** (the pass criteria)

- All libraries are pinned and the evaluation scripts are in the repository.
- The rebuild completes without any file or step from outside the repository.
- The rebuilt model's score is within 2 percentage points of the recorded score.
- The listed settings and admins match the live consoles for both supplier systems.

Any missed criterion means **Fail**. A test that could not be run at all is **Inconclusive**.

**Evidence to upload on the audit**

- The repository requirements file and commit reference.
- The rebuild log and evaluation output.
- Screenshots of the supplier console settings and admin lists.

If the result is Fail, link the audit to the risk above so the failure shows on the risk register.

## Review cadence

| What | How often | Who | Where |
| --- | --- | --- | --- |
| Tooling update | With every change to AI-05 or a supplier setting | Head of IT | Outside SimpleRisk (code repository and change notes) |
| Tooling check (the audit) | Every 365 days, raised 30 days ahead | Head of IT, with the librarian | Compliance → Manage Audits (Active Audits) |
| Admin access review | Each term | Head of IT | Outside SimpleRisk (supplier consoles) |
| Risk management review | As the risk's Next Review Date sets it, at least once a year | Deputy head (academic) | Risk Management → Perform Reviews |

## Entering it in SimpleRisk

Follow the [eight steps in the README](../README.md#entering-an-example-in-simplerisk), using the tables above. For a portfolio, screenshot the control, the mitigation, the test and the first audit.
