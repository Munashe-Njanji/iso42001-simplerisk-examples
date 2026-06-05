# Statement of Applicability (SOA)

*Example Academy · ISO/IEC 42001:2023 AIMS toolkit · illustrative data for a fictional school.*

Excel version, with formulas, drop-down lists and summary sheets: [Statement of Applicability (SOA).xlsx](Statement%20of%20Applicability%20%28SOA%29.xlsx). Values below are the workbook's calculated results.

## How to use

- **Purpose:** Lists all 38 Annex A controls of ISO/IEC 42001:2023 with whether each applies, why, and how far it is implemented (clause 6.1.3).
- **Sheets:** SoA: one row per control. Summary: implementation counts by objective, calculated.
- **How to fill in:** Set Applicable and Implementation status from the drop-down lists. Justify every exclusion. Link each control to its AI risk ID.
- **Status shown:** Implementation status as at the end of the first year. The gap assessment workbook shows the starting point, and each control file describes the state before treatment.
- **Approval:** The headteacher approves the SoA after each management review.

## SoA

| Control | Title | Objective | Applicable | Justification | Implementation status | Owner | Risk ID | ISO/IEC 27001:2022 | NIST AI RMF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A.2.2 | AI policy | A.2 Policies related to AI | Yes | Treats AIR-001: AI is used without agreed limits, so staff decide case by case | Implemented | Deputy head (academic) | AIR-001 | 5.2; A.5.1 | GOVERN 1 |
| A.2.3 | Alignment with other organizational policies | A.2 Policies related to AI | Yes | Treats AIR-002: School policies give conflicting directions on AI use | Partly implemented | Deputy head (academic) | AIR-002 | A.5.1 | GOVERN 1 |
| A.2.4 | Review of the AI policy | A.2 Policies related to AI | Yes | Treats AIR-003: The AI policy falls behind the tools and uses actually in place | Planned | Deputy head (academic) | AIR-003 | A.5.1; 9.3 | GOVERN 1 |
| A.3.2 | AI roles and responsibilities | A.3 Internal organization | Yes | Treats AIR-004: Nobody is clearly answerable when an AI system causes a problem | Implemented | Headteacher | AIR-004 | 5.3; A.5.2 | GOVERN 2 |
| A.3.3 | Reporting of concerns | A.3 Internal organization | Yes | Treats AIR-005: Concerns about AI harm to learners go unreported or unanswered | Partly implemented | Deputy head (academic) | AIR-005 | A.6.8 | GOVERN 4; MEASURE 3 |
| A.4.2 | Resource documentation | A.4 Resources for AI systems | Yes | Treats AIR-006: Resources an AI system depends on are unknown until they fail | Implemented | Head of IT | AIR-006 | A.5.9 | MAP 2 |
| A.4.3 | Data resources | A.4 Resources for AI systems | Yes | Treats AIR-007: Learner data feeds AI systems without a clear record of what, why and for how long | Partly implemented | Data protection lead | AIR-007 | A.5.9; A.5.12 | MAP 2 |
| A.4.4 | Tooling resources | A.4 Resources for AI systems | Yes | Treats AIR-008: AI tools and settings are undocumented, so systems cannot be rebuilt or safely changed | Planned | Head of IT | AIR-008 | A.5.9; A.8.19 | MAP 2 |
| A.4.5 | System and computing resources | A.4 Resources for AI systems | Yes | Treats AIR-009: AI systems fail at critical times because computing and connectivity limits are not planned for | Planned | Head of IT | AIR-009 | A.8.6; A.8.14 | MAP 2 |
| A.4.6 | Human resources | A.4 Resources for AI systems | Yes | Treats AIR-010: Staff lack the skills to use and oversee AI, and key knowledge sits with one person | Partly implemented | Deputy head (academic) | AIR-010 | 7.2; A.6.3 | GOVERN 2; GOVERN 3 |
| A.5.2 | AI system impact assessment process | A.5 Assessing impacts of AI systems | Yes | Treats AIR-011: AI systems are adopted or changed without their impact on learners being assessed | Implemented | Deputy head (academic) | AIR-011 | 6.1.2 | MAP 1; MAP 5 |
| A.5.3 | Documentation of AI system impact assessments | A.5 Assessing impacts of AI systems | Yes | Treats AIR-012: Impact assessment results are lost, incomplete or out of date | Implemented | Data protection lead | AIR-012 | 7.5; A.5.33 | MAP 5; MANAGE 4 |
| A.5.4 | Assessing AI system impact on individuals or groups of individuals | A.5 Assessing impacts of AI systems | Yes | Treats AIR-013: An AI system treats some groups of learners unfairly and no one notices | Partly implemented | Deputy head (academic) | AIR-013 | A.5.34 | MAP 5; MEASURE 2 |
| A.5.5 | Assessing societal impacts of AI systems | A.5 Assessing impacts of AI systems | Yes | Treats AIR-014: The school's AI use has wider effects on learning, access and the environment that are never considered | Planned | Headteacher | AIR-014 | None | MAP 5 |
| A.6.1.2 | Objectives for responsible development of AI system | A.6 AI system life cycle | Yes | Treats AIR-015: AI-05 is built to whatever works technically, with no agreed responsible goals. In full for AI-05; through supplier requirements for bought systems. | Planned | Head of IT | AIR-015 | A.8.25 | GOVERN 1; MAP 1 |
| A.6.1.3 | Processes for responsible AI system design and development | A.6 AI system life cycle | Yes | Treats AIR-016: AI-05 moves from idea to live use without defined stages or an independent sign-off. In full for AI-05; through supplier requirements for bought systems. | Planned | Head of IT | AIR-016 | A.8.25; A.8.27 | GOVERN 1; MAP 2 |
| A.6.2.2 | AI system requirements and specification | A.6 AI system life cycle | Yes | Treats AIR-017: AI systems are adopted or built without written requirements, so nobody can say whether they are fit for purpose. In full for AI-05; through supplier requirements for bought systems. | Planned | Deputy head (academic) | AIR-017 | A.5.8; A.8.26 | MAP 1; MAP 3 |
| A.6.2.3 | Documentation of AI system design and development | A.6 AI system life cycle | Yes | Treats AIR-018: AI-05 design choices are not written down, so the system cannot be reviewed, fixed or handed over. In full for AI-05; through supplier requirements for bought systems. | Planned | Head of IT | AIR-018 | A.5.37; A.8.27 | MAP 2 |
| A.6.2.4 | AI system verification and validation | A.6 AI system life cycle | Yes | Treats AIR-019: AI systems are trusted without evidence that they work on the school's own learners and work. In full for AI-05; through supplier requirements for bought systems. | Partly implemented | Deputy head (academic) | AIR-019 | A.8.29 | MEASURE 1; MEASURE 2 |
| A.6.2.5 | AI system deployment | A.6 AI system life cycle | Yes | Treats AIR-020: An AI system or new AI feature goes live without checks, with the wrong access or settings. In full for AI-05; through supplier requirements for bought systems. | Planned | Head of IT | AIR-020 | A.8.31; A.8.32 | MANAGE 1 |
| A.6.2.6 | AI system operation and monitoring | A.6 AI system life cycle | Yes | Treats AIR-021: AI systems drift or fail in use and nobody notices until a learner or parent is affected. In full for AI-05; through supplier requirements for bought systems. | Planned | Deputy head (academic) | AIR-021 | A.8.6; A.8.16 | MEASURE 3; MANAGE 4 |
| A.6.2.7 | AI system technical documentation | A.6 AI system life cycle | Yes | Treats AIR-022: Staff, governors and auditors cannot find accurate technical information about the AI systems in use. In full for AI-05; through supplier requirements for bought systems. | Planned | Head of IT | AIR-022 | A.5.37 | MAP 2; GOVERN 1 |
| A.6.2.8 | AI system recording of event logs | A.6 AI system life cycle | Yes | Treats AIR-023: The school cannot reconstruct what an AI system output, or what a teacher did with it, when a decision is challenged. In full for AI-05; through supplier requirements for bought systems. | Planned | Head of IT | AIR-023 | A.8.15 | MEASURE 3 |
| A.7.2 | Data for development and enhancement of AI system | A.7 Data for AI systems | Yes | Treats AIR-024: Children's data is used to build or improve AI systems without proper limits, consent or deletion. In full for AI-05; through supplier requirements for bought systems. | Planned | Data protection lead | AIR-024 | A.5.12; A.8.33 | MAP 2; MEASURE 2 |
| A.7.3 | Acquisition of data | A.7 Data for AI systems | Yes | Treats AIR-025: Learner data is reused for AI without a recorded source or lawful basis. In full for AI-05; through supplier requirements for bought systems. | Planned | Head of IT | AIR-025 | A.5.31; A.5.34 | MAP 4; GOVERN 6 |
| A.7.4 | Quality of data for AI systems | A.7 Data for AI systems | Yes | Treats AIR-026: Incomplete or late school data drives wrong AI flags and suggestions. In full for AI-05; through supplier requirements for bought systems. | Planned | Head of IT | AIR-026 | None | MEASURE 2 |
| A.7.5 | Data provenance | A.7 Data for AI systems | Yes | Treats AIR-027: The school cannot trace which data built an AI model or where a learner's data went. In full for AI-05; through supplier requirements for bought systems. | Planned | Head of IT | AIR-027 | A.5.12; A.5.33 | MAP 4; GOVERN 6 |
| A.7.6 | Data preparation | A.7 Data for AI systems | Yes | Treats AIR-028: Poorly prepared data exposes learner identity or skews AI results. In full for AI-05; through supplier requirements for bought systems. | Planned | Head of IT | AIR-028 | A.8.11 | MAP 2; MEASURE 2 |
| A.8.2 | System documentation and information for users | A.8 Information for interested parties of AI systems | Yes | Treats AIR-029: Users misread AI output because nobody told them its limits | Partly implemented | Deputy head (academic) | AIR-029 | A.5.37 | MEASURE 2; GOVERN 4 |
| A.8.3 | External reporting | A.8 Information for interested parties of AI systems | Yes | Treats AIR-030: Families have no clear way to report harm from the school's AI, so problems stay hidden | Planned | Data protection lead | AIR-030 | A.5.5 | GOVERN 4; MANAGE 4 |
| A.8.4 | Communication of incidents | A.8 Information for interested parties of AI systems | Yes | Treats AIR-031: An AI incident is handled quietly or late, and affected families are not told | Implemented | Head of IT | AIR-031 | A.5.24; A.5.26; A.6.8 | MANAGE 4 |
| A.8.5 | Information for interested parties | A.8 Information for interested parties of AI systems | Yes | Treats AIR-032: The school misses a duty to inform an exam board, regulator or governors about its AI use | Planned | Data protection lead | AIR-032 | 7.4; A.5.5 | GOVERN 5 |
| A.9.2 | Processes for responsible use of AI systems | A.9 Use of AI systems | Yes | Treats AIR-033: AI output is acted on without the human check the school promised | Partly implemented | Deputy head (academic) | AIR-033 | A.5.10 | GOVERN 1; MANAGE 2 |
| A.9.3 | Objectives for responsible use of AI system | A.9 Use of AI systems | Yes | Treats AIR-034: AI use drifts from the school's values because nobody measures it | Planned | Deputy head (academic) | AIR-034 | 6.2 | MANAGE 2 |
| A.9.4 | Intended use of the AI system | A.9 Use of AI systems | Yes | Treats AIR-035: AI systems are used for purposes the school never assessed, including sensitive ones | Implemented | Deputy head (academic) | AIR-035 | A.5.10 | MAP 1; MANAGE 2 |
| A.10.2 | Allocating responsibilities | A.10 Third-party and customer relationships | Yes | Treats AIR-036: Nobody owns a task that falls between the school and an AI supplier | Planned | Head of IT | AIR-036 | A.5.2; A.5.19; A.5.20 | GOVERN 6 |
| A.10.3 | Suppliers | A.10 Third-party and customer relationships | Yes | Treats AIR-037: An AI supplier changes, reuses or exposes school data in ways the school never agreed | Partly implemented | Bursar | AIR-037 | A.5.19 to A.5.23 | GOVERN 6; MANAGE 3 |
| A.10.4 | Customers | A.10 Third-party and customer relationships | Yes | Treats AIR-038: Learners, parents or the public rely on AI the school provides without knowing its limits | Planned | Deputy head (academic) | AIR-038 | A.5.14 | GOVERN 5; MANAGE 4 |

## Summary

*Implementation summary*

| Objective | Controls | Implemented | Partly | Planned | % implemented |
| --- | --- | --- | --- | --- | --- |
| A.2 Policies related to AI | 3 | 1 | 1 | 1 | 33% |
| A.3 Internal organization | 2 | 1 | 1 | 0 | 50% |
| A.4 Resources for AI systems | 5 | 1 | 2 | 2 | 20% |
| A.5 Assessing impacts of AI systems | 4 | 2 | 1 | 1 | 50% |
| A.6 AI system life cycle | 9 | 0 | 1 | 8 | 0 |
| A.7 Data for AI systems | 5 | 0 | 0 | 5 | 0 |
| A.8 Information for interested parties of AI systems | 4 | 1 | 1 | 2 | 25% |
| A.9 Use of AI systems | 3 | 1 | 1 | 1 | 33% |
| A.10 Third-party and customer relationships | 3 | 0 | 1 | 2 | 0 |
| Total | 38 | 7 | 9 | 22 | 18% |
