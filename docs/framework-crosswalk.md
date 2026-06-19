# Framework crosswalk

*Example Academy · ISO/IEC 42001:2023 Annex A to related frameworks · [back to README](../README.md)*

Each Annex A control is mapped to the closest parts of three related frameworks. The mapping is the author's own, made at category level to help find related material. It is not an official mapping.

- **ISO/IEC 27001:2022:** the information security management system. Many AIMS controls reuse ISMS processes (policy, roles, suppliers, logging, incidents). Clause numbers are management system clauses; A.x.y are Annex A controls.
- **NIST AI RMF 1.0:** the US National Institute of Standards and Technology's voluntary AI Risk Management Framework, with four functions (Govern, Map, Measure, Manage) split into categories.
- **ISO/IEC 23894:2023:** guidance on AI risk management, built on ISO 31000. Clause 5 is the framework; clause 6 is the risk management process.
- **ISO/IEC 42005:2025:** guidance on AI system impact assessment. Clause 5 is the assessment process; clause 6 is what the assessment records.
- **EU AI Act:** Regulation (EU) 2024/1689, summarised below.

| ISO/IEC 42001 | Title | ISO/IEC 27001:2022 | NIST AI RMF | ISO/IEC 23894:2023 | ISO/IEC 42005:2025 | EU AI Act |
| --- | --- | --- | --- | --- | --- | --- |
| [A.2.2](../controls/A.2.2-ai-policy.md) | AI policy | 5.2; A.5.1 | GOVERN 1 | 5.4.2 | 5.7 | Art 17 |
| [A.2.3](../controls/A.2.3-alignment-with-other-organizational-policies.md) | Alignment with other organizational policies | A.5.1 | GOVERN 1 | 5.3 | 5.3 | Art 17 |
| [A.2.4](../controls/A.2.4-review-of-the-ai-policy.md) | Review of the AI policy | A.5.1; 9.3 | GOVERN 1 | 5.6; 5.7 | None | Art 17 |
| [A.3.2](../controls/A.3.2-ai-roles-and-responsibilities.md) | AI roles and responsibilities | 5.3; A.5.2 | GOVERN 2 | 5.4.3 | 5.6 | Art 14; Art 26(2) |
| [A.3.3](../controls/A.3.3-reporting-of-concerns.md) | Reporting of concerns | A.6.8 | GOVERN 4; MEASURE 3 | 6.2 | None | Art 26(5) |
| [A.4.2](../controls/A.4.2-resource-documentation.md) | Resource documentation | A.5.9 | MAP 2 | 5.4.4 | None | Art 11; Annex IV |
| [A.4.3](../controls/A.4.3-data-resources.md) | Data resources | A.5.9; A.5.12 | MAP 2 | 5.4.4 | 6.4 | Art 10 |
| [A.4.4](../controls/A.4.4-tooling-resources.md) | Tooling resources | A.5.9; A.8.19 | MAP 2 | 5.4.4 | None | Annex IV |
| [A.4.5](../controls/A.4.5-system-and-computing-resources.md) | System and computing resources | A.8.6; A.8.14 | MAP 2 | 5.4.4 | None | Annex IV |
| [A.4.6](../controls/A.4.6-human-resources.md) | Human resources | 7.2; A.6.3 | GOVERN 2; GOVERN 3 | 5.4.4 | None | Art 4 |
| [A.5.2](../controls/A.5.2-ai-system-impact-assessment-process.md) | AI system impact assessment process | 6.1.2 | MAP 1; MAP 5 | 6.4 | 5.2; 5.4; 5.8 | Art 27 |
| [A.5.3](../controls/A.5.3-documentation-of-ai-system-impact-assessments.md) | Documentation of AI system impact assessments | 7.5; A.5.33 | MAP 5; MANAGE 4 | 6.7 | 5.10; 6 | Art 27 |
| [A.5.4](../controls/A.5.4-assessing-ai-system-impact-on-individuals-or-groups-of-individuals.md) | Assessing AI system impact on individuals or groups of individuals | A.5.34 | MAP 5; MEASURE 2 | 6.4.2; 6.4.3 | 6.7.2; 6.8 | Art 27 |
| [A.5.5](../controls/A.5.5-assessing-societal-impacts-of-ai-systems.md) | Assessing societal impacts of AI systems | None | MAP 5 | 6.4.2; 6.4.3 | 6.8.2 | Art 27 |
| [A.6.1.2](../controls/A.6.1.2-objectives-for-responsible-development.md) | Objectives for responsible development of AI system | A.8.25 | GOVERN 1; MAP 1 | 5.4.2 | None | Art 9 |
| [A.6.1.3](../controls/A.6.1.3-responsible-design-and-development-processes.md) | Processes for responsible AI system design and development | A.8.25; A.8.27 | GOVERN 1; MAP 2 | 6.1 | None | Art 17 |
| [A.6.2.2](../controls/A.6.2.2-requirements-and-specification.md) | AI system requirements and specification | A.5.8; A.8.26 | MAP 1; MAP 3 | 6.3 | 6.3 | Art 9; Art 15 |
| [A.6.2.3](../controls/A.6.2.3-design-and-development-documentation.md) | Documentation of AI system design and development | A.5.37; A.8.27 | MAP 2 | 6.7 | 6.5 | Art 11 |
| [A.6.2.4](../controls/A.6.2.4-verification-and-validation.md) | AI system verification and validation | A.8.29 | MEASURE 1; MEASURE 2 | 6.4.3; 6.6 | None | Art 9; Art 15 |
| [A.6.2.5](../controls/A.6.2.5-deployment.md) | AI system deployment | A.8.31; A.8.32 | MANAGE 1 | 6.5.3 | 6.6 | Art 26(1) |
| [A.6.2.6](../controls/A.6.2.6-operation-and-monitoring.md) | AI system operation and monitoring | A.8.6; A.8.16 | MEASURE 3; MANAGE 4 | 6.6 | 5.12 | Art 26(5); Art 72 |
| [A.6.2.7](../controls/A.6.2.7-technical-documentation.md) | AI system technical documentation | A.5.37 | MAP 2; GOVERN 1 | 6.7 | None | Art 11; Annex IV |
| [A.6.2.8](../controls/A.6.2.8-recording-of-event-logs.md) | AI system recording of event logs | A.8.15 | MEASURE 3 | 6.6; 6.7 | None | Art 12; Art 26(6) |
| [A.7.2](../controls/A.7.2-data-for-development-and-enhancement.md) | Data for development and enhancement of AI system | A.5.12; A.8.33 | MAP 2; MEASURE 2 | 6.4.2 | 6.4.2 | Art 10 |
| [A.7.3](../controls/A.7.3-acquisition-of-data.md) | Acquisition of data | A.5.31; A.5.34 | MAP 4; GOVERN 6 | 6.3.3 | None | Art 10 |
| [A.7.4](../controls/A.7.4-quality-of-data-for-ai-systems.md) | Quality of data for AI systems | None | MEASURE 2 | 6.4.3 | 6.4.3 | Art 10 |
| [A.7.5](../controls/A.7.5-data-provenance.md) | Data provenance | A.5.12; A.5.33 | MAP 4; GOVERN 6 | 6.7 | 6.4.2 | Art 10 |
| [A.7.6](../controls/A.7.6-data-preparation.md) | Data preparation | A.8.11 | MAP 2; MEASURE 2 | 6.4.3 | None | Art 10 |
| [A.8.2](../controls/A.8.2-system-documentation-and-information-for-users.md) | System documentation and information for users | A.5.37 | MEASURE 2; GOVERN 4 | 6.2 | None | Art 13; Art 50 |
| [A.8.3](../controls/A.8.3-external-reporting.md) | External reporting | A.5.5 | GOVERN 4; MANAGE 4 | 6.7 | None | Art 73 |
| [A.8.4](../controls/A.8.4-communication-of-incidents.md) | Communication of incidents | A.5.24; A.5.26; A.6.8 | MANAGE 4 | 6.2 | None | Art 73 |
| [A.8.5](../controls/A.8.5-information-for-interested-parties.md) | Information for interested parties | 7.4; A.5.5 | GOVERN 5 | 6.2 | 6.7.3 | Art 26(7); Art 26(11) |
| [A.9.2](../controls/A.9.2-processes-for-responsible-use-of-ai-systems.md) | Processes for responsible use of AI systems | A.5.10 | GOVERN 1; MANAGE 2 | 6.5 | 6.9 | Art 26(1) |
| [A.9.3](../controls/A.9.3-objectives-for-responsible-use-of-ai-system.md) | Objectives for responsible use of AI system | 6.2 | MANAGE 2 | 5.4.2 | None | Art 26 |
| [A.9.4](../controls/A.9.4-intended-use-of-the-ai-system.md) | Intended use of the AI system | A.5.10 | MAP 1; MANAGE 2 | 6.3.2 | 6.3.4; 6.3.5 | Art 5; Art 26(1) |
| [A.10.2](../controls/A.10.2-allocating-responsibilities.md) | Allocating responsibilities | A.5.2; A.5.19; A.5.20 | GOVERN 6 | 5.4.3 | None | Art 25 |
| [A.10.3](../controls/A.10.3-suppliers.md) | Suppliers | A.5.19 to A.5.23 | GOVERN 6; MANAGE 3 | 6.4.2; 6.5 | None | Art 25(4) |
| [A.10.4](../controls/A.10.4-customers.md) | Customers | A.5.14 | GOVERN 5; MANAGE 4 | 6.2 | None | Art 13; Art 50 |

ISO/IEC 42005 is mapped only where a control is about impact assessment or the information it records; None means no close clause. EU AI Act articles are given for orientation: most bind providers of high-risk systems, and Articles 26 and 27 bind deployers. The school, as a deployer outside the EU, uses them as a benchmark only.

## NIST AI RMF categories used

| Category | In short (paraphrased) |
| --- | --- |
| GOVERN 1 | Policies, processes and procedures for AI risk are in place and followed |
| GOVERN 2 | Accountability structures; people are trained and empowered |
| GOVERN 3 | Workforce diversity, equity, inclusion and accessibility inform AI risk work |
| GOVERN 4 | A culture that considers and communicates AI risk |
| GOVERN 5 | Engagement with relevant AI actors and affected people |
| GOVERN 6 | Third-party software, data and supply chain risks are addressed |
| MAP 1 | Context is established and understood |
| MAP 2 | The AI system is categorised |
| MAP 3 | Capabilities, use, goals, benefits and costs are understood |
| MAP 4 | Risks and benefits are mapped for all components, including third-party ones |
| MAP 5 | Impacts on individuals, groups, communities and society are characterised |
| MEASURE 1 | Appropriate methods and metrics are identified and applied |
| MEASURE 2 | AI systems are evaluated for trustworthy characteristics |
| MEASURE 3 | Mechanisms track identified risks over time |
| MEASURE 4 | Feedback about the efficacy of measurement is gathered and assessed |
| MANAGE 1 | Risks are prioritised, responded to and managed |
| MANAGE 2 | Strategies to maximise benefits and minimise negative impacts are planned |
| MANAGE 3 | Risks and benefits from third-party entities are managed |
| MANAGE 4 | Risk treatments, response, recovery and communication are documented and monitored |

## EU AI Act, briefly

The EU Artificial Intelligence Act (Regulation (EU) 2024/1689) applies to AI placed on the market or used in the EU, or whose output is used there. A school in Zimbabwe is not directly bound by it, but it is the most detailed AI law in force and many suppliers design for it. Points that matter for schools:

- **Prohibited practices (Article 5)** have applied since 2 February 2025. They include emotion recognition in education institutions, except for medical or safety reasons. Example Academy's AI policy bars emotion recognition for the same reason.
- **High-risk systems (Annex III, point 3)** include AI used in education to decide admission, evaluate learning outcomes, assess the level of education a person will receive, or monitor learners for prohibited behaviour during tests. AI-02 (marking assistant) and AI-06 (AI-writing indicator) would be in this area if used in the EU.
- **Application dates moved.** Under the AI Omnibus amendments published in the Official Journal in July 2026, the Annex III high-risk requirements apply from 2 December 2027 rather than 2 August 2026. Check the current text before relying on any date.
- **ISO/IEC 42001 is not a harmonised standard** under the Act at the time of writing. Implementing it helps show good governance but does not by itself give a presumption of conformity.

## Zimbabwe

- **Cyber and Data Protection Act [Chapter 12:07]** (Act 5 of 2021, in force 11 March 2022). Section 25 gives data subjects the right not to be subject to a decision based solely on automated processing, including profiling, that has legal or similarly significant effects, unless they consented or a law authorises it. Section 14 gives rights to object and to correction. Sections 11 and 12 restrict sensitive, genetic, biometric and health data. Children's consent is given by a parent or guardian (sections 10 and 26).
- **SI 155 of 2024** sets data controller licensing, data protection officer appointment and breach notification to POTRAZ, the data protection authority, within 24 hours.
- **Zimbabwe National Artificial Intelligence Strategy 2026 to 2030**, launched on 13 March 2026, is policy, not law. It calls for human-centric, transparent and fair AI and for putting the data protection law into practice.
