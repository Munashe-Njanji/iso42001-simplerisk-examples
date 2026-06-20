# ISO/IEC 42001:2023 AI management system in SimpleRisk Core: 38 worked examples

All 38 Annex A controls of ISO/IEC 42001:2023, the standard for an AI management system (AIMS), each traced from the standard to dated, owner-signed evidence the way SimpleRisk Core models it: framework, control, linked AI risk, mitigation plan, compliance test and review cadence.

Around the controls sit the pieces an auditor asks for: an AI system inventory, AI system impact assessments, an AI risk method and treatment plan, the clause 4 to 10 documents, a Statement of Applicability, and a toolkit of Word and Excel files.

It is the companion to [iso27001-simplerisk-examples](https://github.com/Munashe-Njanji/iso27001-simplerisk-examples) and uses the same school and the same layout.

## The scenario

Every example uses the same fictional school, **Example Academy**: a private secondary school in Zimbabwe with about 600 learners, 55 staff and an IT team of one or two people. Names, figures and the current state described in each file are illustrative, not drawn from a real school.

The school is mostly an **AI customer and user**: it buys tools with AI built in. For one system, a small library reading recommender, it is also the **AI producer and provider**, which is why the development and data controls in A.6 and A.7 have a real subject.

Roles used throughout: headteacher, deputy head (academic) as AI governance lead, Head of IT, data protection lead, bursar, exams officer, learning support lead, heads of department, the librarian, an AI working group and the governing body.

### AI systems in scope

| ID | System | School's role | Impact level | Status | Impact assessment |
| --- | --- | --- | --- | --- | --- |
| [AI-01](ai-systems/README.md#ai-01) | Learner progress early-warning analytics | AI customer and user | High | In use | [IA-01](ai-systems/impact-assessments/IA-01.md) |
| [AI-02](ai-systems/README.md#ai-02) | AI marking and feedback assistant | AI customer and user | High | Pilot | [IA-02](ai-systems/impact-assessments/IA-02.md) |
| [AI-03](ai-systems/README.md#ai-03) | Website enquiry chatbot | AI customer and user | Medium | In use | [IA-03](ai-systems/impact-assessments/IA-03.md) |
| [AI-04](ai-systems/README.md#ai-04) | Staff generative AI assistant | AI customer and user | Medium | In use | [IA-04](ai-systems/impact-assessments/IA-04.md) |
| [AI-05](ai-systems/README.md#ai-05) | Library reading recommender | AI producer and provider | Low | In development | [IA-05](ai-systems/impact-assessments/IA-05.md) |
| [AI-06](ai-systems/README.md#ai-06) | AI-writing indicator in the plagiarism checker | AI customer and user | High | In use, with restrictions | [IA-06](ai-systems/impact-assessments/IA-06.md) |
| [AI-07](ai-systems/README.md#ai-07) | Facial recognition attendance (proposed) | Would be AI customer and user | Very High | Rejected after impact assessment | [IA-07](ai-systems/impact-assessments/IA-07.md) |

## How SimpleRisk Core links the records

```mermaid
flowchart LR
    F["Framework<br/>ISO/IEC 42001:2023"] -->|holds| C["Control"]
    S["AI system<br/>inventory entry"] -->|impact assessment| R
    C -->|tested by| T["Compliance test"]
    T -->|run as| A["Audit result<br/>Pass / Fail + evidence"]
    C -->|Control Number on the risk| R["AI risk"]
    R -->|Mitigation tab| M["Mitigation plan"]
    M -.->|attaches the control| C
    A -->|a failed audit links back| R
```

The control sits in the middle: the risk names it, the mitigation attaches it, and the test is defined under it. The AI system inventory and impact assessments live outside SimpleRisk Core and feed the risks.

## The examples

All 38 Annex A controls, grouped by the standard's nine control objectives (A.2 to A.10).

### A.2 Policies related to AI (3)

| Control | Title | Linked AI risk | Likelihood × impact | Test every |
| --- | --- | --- | --- | --- |
| [A.2.2](controls/A.2.2-ai-policy.md) | AI policy | AI is used without agreed limits, so staff decide case by case | High × High | 365 days |
| [A.2.3](controls/A.2.3-alignment-with-other-organizational-policies.md) | Alignment with other organizational policies | School policies give conflicting directions on AI use | Medium × Medium | 365 days |
| [A.2.4](controls/A.2.4-review-of-the-ai-policy.md) | Review of the AI policy | The AI policy falls behind the tools and uses actually in place | Medium × Medium | 90 days |

### A.3 Internal organization (2)

| Control | Title | Linked AI risk | Likelihood × impact | Test every |
| --- | --- | --- | --- | --- |
| [A.3.2](controls/A.3.2-ai-roles-and-responsibilities.md) | AI roles and responsibilities | Nobody is clearly answerable when an AI system causes a problem | Medium × High | 365 days |
| [A.3.3](controls/A.3.3-reporting-of-concerns.md) | Reporting of concerns | Concerns about AI harm to learners go unreported or unanswered | High × High | 90 days |

### A.4 Resources for AI systems (5)

| Control | Title | Linked AI risk | Likelihood × impact | Test every |
| --- | --- | --- | --- | --- |
| [A.4.2](controls/A.4.2-resource-documentation.md) | Resource documentation | Resources an AI system depends on are unknown until they fail | Medium × Medium | 365 days |
| [A.4.3](controls/A.4.3-data-resources.md) | Data resources | Learner data feeds AI systems without a clear record of what, why and for how long | Medium × High | 90 days |
| [A.4.4](controls/A.4.4-tooling-resources.md) | Tooling resources | AI tools and settings are undocumented, so systems cannot be rebuilt or safely changed | Medium × Low | 365 days |
| [A.4.5](controls/A.4.5-system-and-computing-resources.md) | System and computing resources | AI systems fail at critical times because computing and connectivity limits are not planned for | Medium × Medium | 90 days |
| [A.4.6](controls/A.4.6-human-resources.md) | Human resources | Staff lack the skills to use and oversee AI, and key knowledge sits with one person | High × Medium | 365 days |

### A.5 Assessing impacts of AI systems (4)

| Control | Title | Linked AI risk | Likelihood × impact | Test every |
| --- | --- | --- | --- | --- |
| [A.5.2](controls/A.5.2-ai-system-impact-assessment-process.md) | AI system impact assessment process | AI systems are adopted or changed without their impact on learners being assessed | Medium × High | 365 days |
| [A.5.3](controls/A.5.3-documentation-of-ai-system-impact-assessments.md) | Documentation of AI system impact assessments | Impact assessment results are lost, incomplete or out of date | Low × Medium | 90 days |
| [A.5.4](controls/A.5.4-assessing-ai-system-impact-on-individuals-or-groups-of-individuals.md) | Assessing AI system impact on individuals or groups of individuals | An AI system treats some groups of learners unfairly and no one notices | High × Very High | 90 days |
| [A.5.5](controls/A.5.5-assessing-societal-impacts-of-ai-systems.md) | Assessing societal impacts of AI systems | The school's AI use has wider effects on learning, access and the environment that are never considered | Low × Medium | 365 days |

### A.6 AI system life cycle (9)

| Control | Title | Linked AI risk | Likelihood × impact | Test every |
| --- | --- | --- | --- | --- |
| [A.6.1.2](controls/A.6.1.2-objectives-for-responsible-development.md) | Objectives for responsible development of AI system | AI-05 is built to whatever works technically, with no agreed responsible goals | Medium × Medium | 365 days |
| [A.6.1.3](controls/A.6.1.3-responsible-design-and-development-processes.md) | Processes for responsible AI system design and development | AI-05 moves from idea to live use without defined stages or an independent sign-off | High × Medium | 365 days |
| [A.6.2.2](controls/A.6.2.2-requirements-and-specification.md) | AI system requirements and specification | AI systems are adopted or built without written requirements, so nobody can say whether they are fit for purpose | Low × Medium | 365 days |
| [A.6.2.3](controls/A.6.2.3-design-and-development-documentation.md) | Documentation of AI system design and development | AI-05 design choices are not written down, so the system cannot be reviewed, fixed or handed over | High × Low | 90 days |
| [A.6.2.4](controls/A.6.2.4-verification-and-validation.md) | AI system verification and validation | AI systems are trusted without evidence that they work on the school's own learners and work | High × Very High | 90 days |
| [A.6.2.5](controls/A.6.2.5-deployment.md) | AI system deployment | An AI system or new AI feature goes live without checks, with the wrong access or settings | Medium × High | 90 days |
| [A.6.2.6](controls/A.6.2.6-operation-and-monitoring.md) | AI system operation and monitoring | AI systems drift or fail in use and nobody notices until a learner or parent is affected | High × Medium | 30 days |
| [A.6.2.7](controls/A.6.2.7-technical-documentation.md) | AI system technical documentation | Staff, governors and auditors cannot find accurate technical information about the AI systems in use | Medium × Low | 365 days |
| [A.6.2.8](controls/A.6.2.8-recording-of-event-logs.md) | AI system recording of event logs | The school cannot reconstruct what an AI system output, or what a teacher did with it, when a decision is challenged | Medium × High | 90 days |

### A.7 Data for AI systems (5)

| Control | Title | Linked AI risk | Likelihood × impact | Test every |
| --- | --- | --- | --- | --- |
| [A.7.2](controls/A.7.2-data-for-development-and-enhancement.md) | Data for development and enhancement of AI system | Children's data is used to build or improve AI systems without proper limits, consent or deletion | Medium × High | 90 days |
| [A.7.3](controls/A.7.3-acquisition-of-data.md) | Acquisition of data | Learner data is reused for AI without a recorded source or lawful basis | Medium × Medium | 365 days |
| [A.7.4](controls/A.7.4-quality-of-data-for-ai-systems.md) | Quality of data for AI systems | Incomplete or late school data drives wrong AI flags and suggestions | High × Medium | 30 days |
| [A.7.5](controls/A.7.5-data-provenance.md) | Data provenance | The school cannot trace which data built an AI model or where a learner's data went | Medium × Low | 365 days |
| [A.7.6](controls/A.7.6-data-preparation.md) | Data preparation | Poorly prepared data exposes learner identity or skews AI results | High × Medium | 90 days |

### A.8 Information for interested parties of AI systems (4)

| Control | Title | Linked AI risk | Likelihood × impact | Test every |
| --- | --- | --- | --- | --- |
| [A.8.2](controls/A.8.2-system-documentation-and-information-for-users.md) | System documentation and information for users | Users misread AI output because nobody told them its limits | High × High | 365 days |
| [A.8.3](controls/A.8.3-external-reporting.md) | External reporting | Families have no clear way to report harm from the school's AI, so problems stay hidden | Medium × High | 90 days |
| [A.8.4](controls/A.8.4-communication-of-incidents.md) | Communication of incidents | An AI incident is handled quietly or late, and affected families are not told | Low × Very High | 365 days |
| [A.8.5](controls/A.8.5-information-for-interested-parties.md) | Information for interested parties | The school misses a duty to inform an exam board, regulator or governors about its AI use | Low × High | 365 days |

### A.9 Use of AI systems (3)

| Control | Title | Linked AI risk | Likelihood × impact | Test every |
| --- | --- | --- | --- | --- |
| [A.9.2](controls/A.9.2-processes-for-responsible-use-of-ai-systems.md) | Processes for responsible use of AI systems | AI output is acted on without the human check the school promised | High × Medium | 90 days |
| [A.9.3](controls/A.9.3-objectives-for-responsible-use-of-ai-system.md) | Objectives for responsible use of AI system | AI use drifts from the school's values because nobody measures it | Medium × Medium | 90 days |
| [A.9.4](controls/A.9.4-intended-use-of-the-ai-system.md) | Intended use of the AI system | AI systems are used for purposes the school never assessed, including sensitive ones | Medium × High | 365 days |

### A.10 Third-party and customer relationships (3)

| Control | Title | Linked AI risk | Likelihood × impact | Test every |
| --- | --- | --- | --- | --- |
| [A.10.2](controls/A.10.2-allocating-responsibilities.md) | Allocating responsibilities | Nobody owns a task that falls between the school and an AI supplier | Medium × Medium | 365 days |
| [A.10.3](controls/A.10.3-suppliers.md) | Suppliers | An AI supplier changes, reuses or exposes school data in ways the school never agreed | High × High | 365 days |
| [A.10.4](controls/A.10.4-customers.md) | Customers | Learners, parents or the public rely on AI the school provides without knowing its limits | Low × Medium | 365 days |

## AIMS documents (clauses 4 to 10)

The [aims folder](aims/README.md) holds the management system documents certification is based on: context, scope and the school's AI roles; AI policy and leadership; the AI risk method and treatment plan; the AI system impact assessment process; objectives and metrics; support; operational control across the AI life cycle; internal audit; management review; and improvement.

## AI system records

- [AI system inventory](ai-systems/README.md): every AI system, its purpose, data, decision role, owner and impact level.
- [AI system impact assessments](ai-systems/impact-assessments/): one per system, including a supplier proposal (facial recognition attendance) that the assessment rejected.

## AIMS toolkit (Word and Excel)

The [toolkit folder](toolkit/) holds ready-to-adapt Word and Excel files. The workbooks use live formulas, drop-down lists and summary sheets. Each file has a Markdown version beside it so it reads on GitHub.

| Folder | Read on GitHub | Word or Excel file |
| --- | --- | --- |
| 1. Gap Assessment | [Gap Assessment Plan](toolkit/1.%20Gap%20Assessment/Gap%20Assessment%20Plan.md)<br>[Guidance on Gap Assessment](toolkit/1.%20Gap%20Assessment/Guidance%20on%20Gap%20Assessment.md) | [Gap Assessment Plan.xlsx](toolkit/1.%20Gap%20Assessment/Gap%20Assessment%20Plan.xlsx)<br>[Guidance on Gap Assessment.docx](toolkit/1.%20Gap%20Assessment/Guidance%20on%20Gap%20Assessment.docx) |
| 2. SOA | [Statement of Applicability (SOA)](toolkit/2.%20SOA/Statement%20of%20Applicability%20%28SOA%29.md) | [Statement of Applicability (SOA).xlsx](toolkit/2.%20SOA/Statement%20of%20Applicability%20%28SOA%29.xlsx) |
| 3. AI Risk Register | [AI Risk Register](toolkit/3.%20AI%20Risk%20Register/AI%20Risk%20Register.md)<br>[Guidance for Completing the AI Risk Register](toolkit/3.%20AI%20Risk%20Register/Guidance%20for%20Completing%20the%20AI%20Risk%20Register.md) | [AI Risk Register.xlsx](toolkit/3.%20AI%20Risk%20Register/AI%20Risk%20Register.xlsx)<br>[Guidance for Completing the AI Risk Register.docx](toolkit/3.%20AI%20Risk%20Register/Guidance%20for%20Completing%20the%20AI%20Risk%20Register.docx) |
| 4. AI System Impact Assessment | [AI System Impact Assessment Register](toolkit/4.%20AI%20System%20Impact%20Assessment/AI%20System%20Impact%20Assessment%20Register.md)<br>[AI System Impact Assessment - Marking Assistant](toolkit/4.%20AI%20System%20Impact%20Assessment/AI%20System%20Impact%20Assessment%20-%20Marking%20Assistant.md) | [AI System Impact Assessment Register.xlsx](toolkit/4.%20AI%20System%20Impact%20Assessment/AI%20System%20Impact%20Assessment%20Register.xlsx)<br>[AI System Impact Assessment - Marking Assistant.docx](toolkit/4.%20AI%20System%20Impact%20Assessment/AI%20System%20Impact%20Assessment%20-%20Marking%20Assistant.docx) |
| 5. AI System Inventory | [AI System Inventory](toolkit/5.%20AI%20System%20Inventory/AI%20System%20Inventory.md) | [AI System Inventory.xlsx](toolkit/5.%20AI%20System%20Inventory/AI%20System%20Inventory.xlsx) |
| 6. AI Policy | [AI Policy](toolkit/6.%20AI%20Policy/AI%20Policy.md)<br>[Generative AI Acceptable Use Rules](toolkit/6.%20AI%20Policy/Generative%20AI%20Acceptable%20Use%20Rules.md) | [AI Policy.docx](toolkit/6.%20AI%20Policy/AI%20Policy.docx)<br>[Generative AI Acceptable Use Rules.docx](toolkit/6.%20AI%20Policy/Generative%20AI%20Acceptable%20Use%20Rules.docx) |
| 7. Scope and Context | [AIMS Scope and Context](toolkit/7.%20Scope%20and%20Context/AIMS%20Scope%20and%20Context.md) | [AIMS Scope and Context.docx](toolkit/7.%20Scope%20and%20Context/AIMS%20Scope%20and%20Context.docx) |
| 8. AI Literacy and Training Plan | [AI Literacy and Training Plan](toolkit/8.%20AI%20Literacy%20and%20Training%20Plan/AI%20Literacy%20and%20Training%20Plan.md) | [AI Literacy and Training Plan.docx](toolkit/8.%20AI%20Literacy%20and%20Training%20Plan/AI%20Literacy%20and%20Training%20Plan.docx) |
| 9. Management Review | [Management Review Meeting](toolkit/9.%20Management%20Review/Management%20Review%20Meeting.md)<br>[Performance Measurement](toolkit/9.%20Management%20Review/Performance%20Measurement.md) | [Management Review Meeting.docx](toolkit/9.%20Management%20Review/Management%20Review%20Meeting.docx)<br>[Performance Measurement.xlsx](toolkit/9.%20Management%20Review/Performance%20Measurement.xlsx) |
| 10. AIMS Checklists | [AIMS Implementation Checklist](toolkit/10.%20AIMS%20Checklists/AIMS%20Implementation%20Checklist.md)<br>[Mandatory AIMS Documentation Checklist](toolkit/10.%20AIMS%20Checklists/Mandatory%20AIMS%20Documentation%20Checklist.md) | [AIMS Implementation Checklist.docx](toolkit/10.%20AIMS%20Checklists/AIMS%20Implementation%20Checklist.docx)<br>[Mandatory AIMS Documentation Checklist.docx](toolkit/10.%20AIMS%20Checklists/Mandatory%20AIMS%20Documentation%20Checklist.docx) |
| 11. Internal Audit | [Internal Audit Plan](toolkit/11.%20Internal%20Audit/Internal%20Audit%20Plan.md)<br>[Internal Audit Checklist](toolkit/11.%20Internal%20Audit/Internal%20Audit%20Checklist.md) | [Internal Audit Plan.docx](toolkit/11.%20Internal%20Audit/Internal%20Audit%20Plan.docx)<br>[Internal Audit Checklist.xlsx](toolkit/11.%20Internal%20Audit/Internal%20Audit%20Checklist.xlsx) |
| 12. AIMS Registers | [AI Incident and Concerns Log](toolkit/12.%20AIMS%20Registers/AI%20Incident%20and%20Concerns%20Log.md)<br>[AI Supplier Register](toolkit/12.%20AIMS%20Registers/AI%20Supplier%20Register.md)<br>[Legal and Regulatory Register](toolkit/12.%20AIMS%20Registers/Legal%20and%20Regulatory%20Register.md)<br>[Data Quality and Provenance Register](toolkit/12.%20AIMS%20Registers/Data%20Quality%20and%20Provenance%20Register.md)<br>[AI Training Register](toolkit/12.%20AIMS%20Registers/AI%20Training%20Register.md) | [AI Incident and Concerns Log.xlsx](toolkit/12.%20AIMS%20Registers/AI%20Incident%20and%20Concerns%20Log.xlsx)<br>[AI Supplier Register.xlsx](toolkit/12.%20AIMS%20Registers/AI%20Supplier%20Register.xlsx)<br>[Legal and Regulatory Register.xlsx](toolkit/12.%20AIMS%20Registers/Legal%20and%20Regulatory%20Register.xlsx)<br>[Data Quality and Provenance Register.xlsx](toolkit/12.%20AIMS%20Registers/Data%20Quality%20and%20Provenance%20Register.xlsx)<br>[AI Training Register.xlsx](toolkit/12.%20AIMS%20Registers/AI%20Training%20Register.xlsx) |
| 13. AI Supplier Due Diligence | [AI Supplier Due Diligence Questionnaire](toolkit/13.%20AI%20Supplier%20Due%20Diligence/AI%20Supplier%20Due%20Diligence%20Questionnaire.md) | [AI Supplier Due Diligence Questionnaire.docx](toolkit/13.%20AI%20Supplier%20Due%20Diligence/AI%20Supplier%20Due%20Diligence%20Questionnaire.docx) |
| 14. Return on Investment (ROI) | [Return on Investment (ROI)](toolkit/14.%20Return%20on%20Investment%20%28ROI%29/Return%20on%20Investment%20%28ROI%29.md) | [Return on Investment (ROI).docx](toolkit/14.%20Return%20on%20Investment%20%28ROI%29/Return%20on%20Investment%20%28ROI%29.docx) |

## Supporting documents

- [Statement of Applicability](docs/statement-of-applicability.md): every control, whether it applies and why (clause 6.1.3).
- [AI risk register](docs/risk-register.md): the linked risk from every example in one table.
- [Audit calendar](docs/audit-calendar.md): every compliance test grouped by how often it runs.
- [Framework crosswalk](docs/framework-crosswalk.md): every control mapped to ISO/IEC 27001:2022, the NIST AI RMF 1.0, ISO/IEC 23894:2023, ISO/IEC 42005:2025 and the EU AI Act, with notes on Zimbabwean law. Also as [CSV](data/framework-crosswalk.csv).

The AI Risk Register workbook holds the 38 control-linked risks plus 26 further school scenarios, 64 in all.

Flat data files: [`data/controls-summary.csv`](data/controls-summary.csv) and [`data/ai-system-inventory.csv`](data/ai-system-inventory.csv).

Each control file follows the same layout: why this control, the control, the linked AI risk, the mitigation plan, the compliance test (steps, pass criteria, evidence) and the review cadence.

## Entering an example in SimpleRisk

Do it in this order, because the risk, mitigation and test all point back to the framework and control. Menu names follow SimpleRisk's own help pages and may differ slightly between versions.

1. **Set up dropdown values.** Under Configure → Add and Remove Values, add the Control Class, Phase (Govern, Map, Measure, Manage), Family (the nine objectives) and Priority values, and the AI risk Categories used here, if they are missing.
2. **Create the framework once.** Governance → Define Control Frameworks, press +, name it ISO/IEC 42001:2023 with a one-line Framework Description, and press Add.
3. **Create the control.** On the same page, Create Controls, and fill in the fields from the example's control table. Under Mapped Control Frameworks, use Add Mapping to link it to the ISO/IEC 42001 framework with its control number.
4. **Submit the risk.** Risk Management → Submit Risk, filling in the linked risk table, including Control Regulation and Control Number. Put the Annex C reference and the AI system ID in Additional Notes.
5. **Plan the mitigation.** Open the risk, go to its Mitigation tab, press Edit Mitigation, fill in the mitigation table, add the control in the Mitigation controls card, and save.
6. **Review the risk.** Risk Management → Perform Reviews, approve the risk, choose a Next Step, add a comment, and keep or override the proposed Next Review Date.
7. **Define the test.** Compliance → Define Tests, add a test under the control, and fill in the fields, Test Steps and Expected Results.
8. **Run the first audit.** Press Initiate Audit on the test. When done, open the audit, upload the evidence, choose Pass, Fail or Inconclusive as the Test Result, write a short Summary, and submit. If it fails, link the result to the risk.

## Importing the controls automatically

[`scripts/import_controls.py`](scripts/import_controls.py) creates all 38 controls in SimpleRisk through its API v2 and maps them to the ISO/IEC 42001:2023 framework, creating the framework if it is missing. It skips any control number that already exists, so it is safe to run twice. It needs SimpleRisk's API Extra for an API key and uses only the Python standard library. Risks, mitigations and tests are still entered by hand.

```bash
python3 scripts/import_controls.py --url https://simplerisk.example.org --dry-run
export SIMPLERISK_API_KEY=your-key
python3 scripts/import_controls.py --url https://simplerisk.example.org
```

## Notes and limits

- **Risk scores depend on your setup.** SimpleRisk turns Classic likelihood and impact into a score using the formula under Settings → Risk Configuration, so no SimpleRisk scores are given. The AIMS risk method uses a simple likelihood × impact scale for its own ranking.
- **Dropdown values are examples.** Categories, cost ranges, classes and families depend on how your instance is configured. Using NIST AI RMF functions as the Phase is a choice made here, not a SimpleRisk default.
- **Control descriptions are paraphrased.** Control numbers and titles follow ISO/IEC 42001:2023 Annex A (Table A.1); each requirement is a plain-language summary, not the standard's text. Get the standard from ISO or your national standards body for the authoritative wording, and use Annex B for implementation guidance.
- **The crosswalk is an own mapping.** It is made at category level to help navigation. NIST publishes its own crosswalks between the AI RMF and ISO standards; use those where precision matters.
- **Legal references are for orientation, not advice.** They were checked in December 2026 and may change.
- **Not affiliated.** This is an independent example set, not produced by or endorsed by ISO, IEC, NIST or SimpleRisk.

## Sources

- ISO/IEC 42001:2023 Information technology, Artificial intelligence, Management system (ISO), Annex A control list checked against two independent published listings.
- [NIST AI Risk Management Framework (AI RMF 1.0)](https://www.nist.gov/itl/ai-risk-management-framework)
- [Cyber and Data Protection Act [Chapter 12:07], ZimLII](https://zimlii.org/akn/zw/act/2021/5/eng@2022-03-11)
- [Zimbabwe National AI Strategy 2026 to 2030 launch, UN Zimbabwe](https://zimbabwe.un.org/en/node/311859)
- [Managing frameworks and controls in SimpleRisk](https://support.simplerisk.com/kb/managing-frameworks-and-controls-in-simplerisk)
- [Control tests and evidence collection in SimpleRisk](https://support.simplerisk.com/kb/02-07-control-tests-and-evidence-collection)

## Licence

Released under the [MIT Licence](LICENSE). You may reuse and adapt the material, keeping the copyright notice.

## Author

Munashe Njanji · Software • Systems • Information Security
