# Statement of Applicability

*Example Academy · ISO/IEC 42001:2023 Annex A · [back to README](../README.md)*

ISO/IEC 42001 clause 6.1.3 asks for a Statement of Applicability (SoA) that lists the necessary controls, justifies including them and justifies any exclusion, whether or not they come from Annex A.

This is an example for a fictional school. A real SoA records the organisation's own decisions and implementation status and is approved by top management.

Every Annex A control applies. The development and data controls (A.6, A.7) apply in full to the in-house reading recommender (AI-05) and, for supplier systems, through supplier requirements and acceptance testing.

| Control | Title | Objective | Applies | Justification |
| --- | --- | --- | --- | --- |
| [A.2.2](../controls/A.2.2-ai-policy.md) | AI policy | A.2 | Yes | Treats the risk: AI is used without agreed limits, so staff decide case by case |
| [A.2.3](../controls/A.2.3-alignment-with-other-organizational-policies.md) | Alignment with other organizational policies | A.2 | Yes | Treats the risk: School policies give conflicting directions on AI use |
| [A.2.4](../controls/A.2.4-review-of-the-ai-policy.md) | Review of the AI policy | A.2 | Yes | Treats the risk: The AI policy falls behind the tools and uses actually in place |
| [A.3.2](../controls/A.3.2-ai-roles-and-responsibilities.md) | AI roles and responsibilities | A.3 | Yes | Treats the risk: Nobody is clearly answerable when an AI system causes a problem |
| [A.3.3](../controls/A.3.3-reporting-of-concerns.md) | Reporting of concerns | A.3 | Yes | Treats the risk: Concerns about AI harm to learners go unreported or unanswered |
| [A.4.2](../controls/A.4.2-resource-documentation.md) | Resource documentation | A.4 | Yes | Treats the risk: Resources an AI system depends on are unknown until they fail |
| [A.4.3](../controls/A.4.3-data-resources.md) | Data resources | A.4 | Yes | Treats the risk: Learner data feeds AI systems without a clear record of what, why and for how long |
| [A.4.4](../controls/A.4.4-tooling-resources.md) | Tooling resources | A.4 | Yes | Treats the risk: AI tools and settings are undocumented, so systems cannot be rebuilt or safely changed |
| [A.4.5](../controls/A.4.5-system-and-computing-resources.md) | System and computing resources | A.4 | Yes | Treats the risk: AI systems fail at critical times because computing and connectivity limits are not planned for |
| [A.4.6](../controls/A.4.6-human-resources.md) | Human resources | A.4 | Yes | Treats the risk: Staff lack the skills to use and oversee AI, and key knowledge sits with one person |
| [A.5.2](../controls/A.5.2-ai-system-impact-assessment-process.md) | AI system impact assessment process | A.5 | Yes | Treats the risk: AI systems are adopted or changed without their impact on learners being assessed |
| [A.5.3](../controls/A.5.3-documentation-of-ai-system-impact-assessments.md) | Documentation of AI system impact assessments | A.5 | Yes | Treats the risk: Impact assessment results are lost, incomplete or out of date |
| [A.5.4](../controls/A.5.4-assessing-ai-system-impact-on-individuals-or-groups-of-individuals.md) | Assessing AI system impact on individuals or groups of individuals | A.5 | Yes | Treats the risk: An AI system treats some groups of learners unfairly and no one notices |
| [A.5.5](../controls/A.5.5-assessing-societal-impacts-of-ai-systems.md) | Assessing societal impacts of AI systems | A.5 | Yes | Treats the risk: The school's AI use has wider effects on learning, access and the environment that are never considered |
| [A.6.1.2](../controls/A.6.1.2-objectives-for-responsible-development.md) | Objectives for responsible development of AI system | A.6 | Yes: in full for AI-05; through supplier requirements for bought systems | Treats the risk: AI-05 is built to whatever works technically, with no agreed responsible goals |
| [A.6.1.3](../controls/A.6.1.3-responsible-design-and-development-processes.md) | Processes for responsible AI system design and development | A.6 | Yes: in full for AI-05; through supplier requirements for bought systems | Treats the risk: AI-05 moves from idea to live use without defined stages or an independent sign-off |
| [A.6.2.2](../controls/A.6.2.2-requirements-and-specification.md) | AI system requirements and specification | A.6 | Yes: in full for AI-05; through supplier requirements for bought systems | Treats the risk: AI systems are adopted or built without written requirements, so nobody can say whether they are fit for purpose |
| [A.6.2.3](../controls/A.6.2.3-design-and-development-documentation.md) | Documentation of AI system design and development | A.6 | Yes: in full for AI-05; through supplier requirements for bought systems | Treats the risk: AI-05 design choices are not written down, so the system cannot be reviewed, fixed or handed over |
| [A.6.2.4](../controls/A.6.2.4-verification-and-validation.md) | AI system verification and validation | A.6 | Yes: in full for AI-05; through supplier requirements for bought systems | Treats the risk: AI systems are trusted without evidence that they work on the school's own learners and work |
| [A.6.2.5](../controls/A.6.2.5-deployment.md) | AI system deployment | A.6 | Yes: in full for AI-05; through supplier requirements for bought systems | Treats the risk: An AI system or new AI feature goes live without checks, with the wrong access or settings |
| [A.6.2.6](../controls/A.6.2.6-operation-and-monitoring.md) | AI system operation and monitoring | A.6 | Yes: in full for AI-05; through supplier requirements for bought systems | Treats the risk: AI systems drift or fail in use and nobody notices until a learner or parent is affected |
| [A.6.2.7](../controls/A.6.2.7-technical-documentation.md) | AI system technical documentation | A.6 | Yes: in full for AI-05; through supplier requirements for bought systems | Treats the risk: Staff, governors and auditors cannot find accurate technical information about the AI systems in use |
| [A.6.2.8](../controls/A.6.2.8-recording-of-event-logs.md) | AI system recording of event logs | A.6 | Yes: in full for AI-05; through supplier requirements for bought systems | Treats the risk: The school cannot reconstruct what an AI system output, or what a teacher did with it, when a decision is challenged |
| [A.7.2](../controls/A.7.2-data-for-development-and-enhancement.md) | Data for development and enhancement of AI system | A.7 | Yes: in full for AI-05; through supplier requirements for bought systems | Treats the risk: Children's data is used to build or improve AI systems without proper limits, consent or deletion |
| [A.7.3](../controls/A.7.3-acquisition-of-data.md) | Acquisition of data | A.7 | Yes: in full for AI-05; through supplier requirements for bought systems | Treats the risk: Learner data is reused for AI without a recorded source or lawful basis |
| [A.7.4](../controls/A.7.4-quality-of-data-for-ai-systems.md) | Quality of data for AI systems | A.7 | Yes: in full for AI-05; through supplier requirements for bought systems | Treats the risk: Incomplete or late school data drives wrong AI flags and suggestions |
| [A.7.5](../controls/A.7.5-data-provenance.md) | Data provenance | A.7 | Yes: in full for AI-05; through supplier requirements for bought systems | Treats the risk: The school cannot trace which data built an AI model or where a learner's data went |
| [A.7.6](../controls/A.7.6-data-preparation.md) | Data preparation | A.7 | Yes: in full for AI-05; through supplier requirements for bought systems | Treats the risk: Poorly prepared data exposes learner identity or skews AI results |
| [A.8.2](../controls/A.8.2-system-documentation-and-information-for-users.md) | System documentation and information for users | A.8 | Yes | Treats the risk: Users misread AI output because nobody told them its limits |
| [A.8.3](../controls/A.8.3-external-reporting.md) | External reporting | A.8 | Yes | Treats the risk: Families have no clear way to report harm from the school's AI, so problems stay hidden |
| [A.8.4](../controls/A.8.4-communication-of-incidents.md) | Communication of incidents | A.8 | Yes | Treats the risk: An AI incident is handled quietly or late, and affected families are not told |
| [A.8.5](../controls/A.8.5-information-for-interested-parties.md) | Information for interested parties | A.8 | Yes | Treats the risk: The school misses a duty to inform an exam board, regulator or governors about its AI use |
| [A.9.2](../controls/A.9.2-processes-for-responsible-use-of-ai-systems.md) | Processes for responsible use of AI systems | A.9 | Yes | Treats the risk: AI output is acted on without the human check the school promised |
| [A.9.3](../controls/A.9.3-objectives-for-responsible-use-of-ai-system.md) | Objectives for responsible use of AI system | A.9 | Yes | Treats the risk: AI use drifts from the school's values because nobody measures it |
| [A.9.4](../controls/A.9.4-intended-use-of-the-ai-system.md) | Intended use of the AI system | A.9 | Yes | Treats the risk: AI systems are used for purposes the school never assessed, including sensitive ones |
| [A.10.2](../controls/A.10.2-allocating-responsibilities.md) | Allocating responsibilities | A.10 | Yes | Treats the risk: Nobody owns a task that falls between the school and an AI supplier |
| [A.10.3](../controls/A.10.3-suppliers.md) | Suppliers | A.10 | Yes | Treats the risk: An AI supplier changes, reuses or exposes school data in ways the school never agreed |
| [A.10.4](../controls/A.10.4-customers.md) | Customers | A.10 | Yes | Treats the risk: Learners, parents or the public rely on AI the school provides without knowing its limits |

**Controls added beyond Annex A:** none in this example. The school's information security controls come from its ISO/IEC 27001 ISMS.

Implementation status for each control is in the [SoA workbook](../toolkit/2.%20SOA/Statement%20of%20Applicability%20%28SOA%29.md).
