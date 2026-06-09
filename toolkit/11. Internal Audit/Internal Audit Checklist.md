# Internal Audit Checklist

*Example Academy · ISO/IEC 42001:2023 AIMS toolkit · illustrative data for a fictional school.*

Excel version, with formulas, drop-down lists and summary sheets: [Internal Audit Checklist.xlsx](Internal%20Audit%20Checklist.xlsx). Values below are the workbook's calculated results.

## How to use

- **Purpose:** Checklist for internal audits of the AIMS against ISO/IEC 42001:2023 clauses 4 to 10 and Annex A (clause 9.2).
- **Sheets:** Clauses and Annex A: one question per requirement with the evidence to sample. Summary: counts of findings, calculated.
- **How to fill in:** Record the finding for each question (Conforms, Minor NC, Major NC, Observation, Not audited), the evidence seen and the auditor's notes.

## Clauses

| Clause | Area | Audit question | Evidence to sample | Finding | Evidence seen | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| 4.1 | Context | Are internal and external issues, and the school's roles for its AI systems, determined? | Context document; role statement | Conforms | Sampled in Term 1 audit |  |
| 4.2 | Context | Are interested parties and their relevant requirements determined? | Interested parties table | Not audited |  |  |
| 4.3 | Context | Is the AIMS scope defined and documented? | Approved scope | Not audited |  |  |
| 4.4 | Context | Is the AIMS established with its processes? | Process description | Not audited |  |  |
| 5.1 | Leadership | Does top management lead and support the AIMS? | Minutes; resources | Not audited |  |  |
| 5.2 | Leadership | Is there an approved, communicated AI policy? | Signed policy; publication | Conforms | Sampled in Term 1 audit |  |
| 5.3 | Leadership | Are AIMS roles, responsibilities and authorities assigned? | Roles table | Conforms | Sampled in Term 1 audit |  |
| 6.1.1 | Planning | Are risks and opportunities for the AIMS addressed? | Planning records | Not audited |  |  |
| 6.1.2 | Planning | Is there a defined AI risk assessment process with criteria? | Risk method | Not audited |  |  |
| 6.1.3 | Planning | Is there an AI risk treatment process, a Statement of Applicability and a treatment plan? | SoA; treatment plan | Not audited |  |  |
| 6.1.4 | Planning | Is there a defined AI system impact assessment process? | Impact assessment process | Conforms | Sampled in Term 1 audit |  |
| 6.2 | Planning | Are measurable AI objectives set with plans? | Objectives table | Not audited |  |  |
| 6.3 | Planning | Are changes to the AIMS planned? | Change records | Not audited |  |  |
| 7.1 | Support | Are resources provided? | Budget; time allocation | Not audited |  |  |
| 7.2 | Support | Is competence determined and recorded? | Training records | Not audited |  |  |
| 7.3 | Support | Are people aware of the AI policy and their part? | Awareness records; interviews | Not audited |  |  |
| 7.4 | Support | Is AIMS communication planned? | Communication plan | Not audited |  |  |
| 7.5 | Support | Is documented information controlled? | Document control | Not audited |  |  |
| 8.1 | Operation | Are AIMS processes planned and controlled, including outsourced ones? | Life cycle gate records | Not audited |  |  |
| 8.2 | Operation | Are AI risk assessments done at planned intervals and on change? | Dated risk register | Not audited |  |  |
| 8.3 | Operation | Is the AI risk treatment plan carried out? | Treatment progress | Not audited |  |  |
| 8.4 | Operation | Are AI system impact assessments done at planned intervals and on change? | Impact assessments | Conforms | Sampled in Term 1 audit |  |
| 9.1 | Performance | Is AIMS performance monitored and evaluated? | Measurement results | Minor NC | O4 fairness measure not recorded for history |  |
| 9.2 | Performance | Are internal audits planned and done? | Audit programme; reports | Not audited |  |  |
| 9.3 | Performance | Does management review the AIMS? | Review minutes | Not audited |  |  |
| 10.1 | Improvement | Is the AIMS continually improved? | Improvement log | Not audited |  |  |
| 10.2 | Improvement | Are nonconformities corrected with root causes found? | Corrective action log | Not audited |  |  |

## Annex A

| Control | Title | Audit question | Evidence to sample | Finding | Evidence seen | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| A.2.2 | AI policy | Is the control operating? Check: Show that the AI policy is approved, current, known to staff and matched by practice. | The approved policy with the governors' minute reference.; The acknowledgement report, dated within the audit window.; A screenshot of the parent summary page.; Interview notes signed by the tester. | Not audited |  |  |
| A.2.3 | Alignment with other organizational policies | Is the control operating? Check: Show that every policy affected by AI is identified, cross-referenced and free of conflict with the AI policy. | The policy alignment map with its last update date.; Extracts of the AI clause from each affected policy.; The conflict log, exported within the audit window. | Not audited |  |  |
| A.2.4 | Review of the AI policy | Is the control operating? Check: Show that triggers are logged and that each one led to a recorded policy review within 30 days. | The trigger log, exported within the audit window.; Review records for the period with working group minute references.; The incident register extract for the same period. | Not audited |  |  |
| A.3.2 | AI roles and responsibilities | Is the control operating? Check: Show that every AI management task has one accountable role, that role holders have accepted their duties and that they know them. | The responsibility matrix with its approval date.; Signed acceptance records for each role holder.; Job description extracts showing AI duties.; Interview notes signed by the tester. | Not audited |  |  |
| A.3.3 | Reporting of concerns | Is the control operating? Check: Show that the concern route is known and working, and that every concern is acknowledged, investigated and closed. | The concern log, exported within the audit window.; The test concern record with its acknowledgement time.; Interview notes signed by the tester. | Not audited |  |  |
| A.4.2 | Resource documentation | Is the control operating? Check: Show that every AI system has a complete, current resource record that matches reality. | The inventory export with resource fields, dated within the audit window.; Screenshots of the three sampled systems' settings.; The contract register extract.; Owner confirmation records. | Not audited |  |  |
| A.4.3 | Data resources | Is the control operating? Check: Show that every data set used by an AI system is registered, approved and matches what is actually sent or used. | The data resource register, exported within the audit window.; The AI-01 sample export with personal values masked.; Supplier data confirmations. | Not audited |  |  |
| A.4.4 | Tooling resources | Is the control operating? Check: Show that AI tooling is recorded well enough to rebuild the in-house model and to know who controls supplier settings. | The repository requirements file and commit reference.; The rebuild log and evaluation output.; Screenshots of the supplier console settings and admin lists. | Not audited |  |  |
| A.4.5 | System and computing resources | Is the control operating? Check: Show that computing and hosting are recorded for every AI system and that the in-house model can be restored. | The restore log with start and finish times.; The link failover test record.; The generator log extract.; Supplier hosting confirmations. | Not audited |  |  |
| A.4.6 | Human resources | Is the control operating? Check: Show that people in AI roles have the skills listed for them and that no AI system depends on one untrained person. | The competence matrix with training dates.; The AI-06 user list and training record comparison.; The AI-05 change record made by the backup.; Interview notes signed by the tester. | Not audited |  |  |
| A.5.2 | AI system impact assessment process | Is the control operating? Check: Show that the impact assessment process is written, followed before adoption and linked to purchasing. | The approved impact assessment process.; Screening forms for the period with dates.; The purchase record search results. | Not audited |  |  |
| A.5.3 | Documentation of AI system impact assessments | Is the control operating? Check: Show that every impact assessment is complete, findable, current and linked to its risk. | A listing of the controlled folder with record dates.; Completed field checklist for each record.; Screenshots of the published summaries. | Not audited |  |  |
| A.5.4 | Assessing AI system impact on individuals or groups of individuals | Is the control operating? Check: Show that individual and group impacts are assessed and that AI outputs do not fall unfairly on any group of learners. | The group outcome calculation, with no learner names.; Investigation records for any group above threshold.; The 10 sampled case records with names masked.; Signed assessment pages. | Not audited |  |  |
| A.5.5 | Assessing societal impacts of AI systems | Is the control operating? Check: Show that wider effects are assessed for each system and reviewed together each year, with findings reported to governors. | The yearly wider effects review.; Parent survey access figures.; The essay comparison record with names removed.; The governors' minute reference. | Not audited |  |  |
| A.6.1.2 | Objectives for responsible development of AI system | Is the control operating? Check: Show that responsible development objectives are set, approved, measurable and traced into AI-05 and into supplier requirements. | The objectives document with the working group minute reference.; The trace table for the three sampled objectives.; The supplier requirements template, with its version and date.; Tester notes from the conversation with the Head of IT. | Not audited |  |  |
| A.6.1.3 | Processes for responsible AI system design and development | Is the control operating? Check: Show that in-house AI work follows the approved stages, with gate records and an independent sign-off. | The development procedure with its approval record.; The AI-05 gate checklists for each passed stage.; The IA-05 cover page showing its completion date. | Not audited |  |  |
| A.6.2.2 | AI system requirements and specification | Is the control operating? Check: Show that each AI system has an approved specification with numbered, testable requirements. | An export of the requirements register.; The three sampled specifications with their approval records.; The supplier's dated written response. | Not audited |  |  |
| A.6.2.3 | Documentation of AI system design and development | Is the control operating? Check: Show that the AI-05 design record is complete and current, and that supplier design summaries are on file. | A copy of the AI-05 design record with its last updated date.; The two sampled decision log entries.; The supplier design summaries for AI-01 and AI-02, with version numbers. | Not audited |  |  |
| A.6.2.4 | AI system verification and validation | Is the control operating? Check: Show that each AI system has a current test plan, has been tested on local data, and that failed criteria were acted on. | The test plans with their requirement links.; The AI-02 comparison sheet and the AI-06 score sheet, with learner names removed.; The signed validation reports for the period.; The log of failed criteria and decisions. | Not audited |  |  |
| A.6.2.5 | AI system deployment | Is the control operating? Check: Show that every AI deployment in the period followed an approved plan and passed its go-live checks. | The list of deployments with plan approval dates.; The completed go-live checklists.; Screenshots from the test accounts, dated within the audit window. | Not audited |  |  |
| A.6.2.6 | AI system operation and monitoring | Is the control operating? Check: Show that each AI system in use was monitored this month against its measures, and that breaches were acted on. | The monitoring sheets for the month.; The AI-03 sample record with visitor details removed.; The incident or change references for each breach. | Not audited |  |  |
| A.6.2.7 | AI system technical documentation | Is the control operating? Check: Show that every AI system has a complete, current technical file and that staff can use the user guides. | A listing of the technical file folder with dates.; The three sampled technical files.; Tester notes from the teacher conversations. | Not audited |  |  |
| A.6.2.8 | AI system recording of event logs | Is the control operating? Check: Show that each AI system logs the agreed events, keeps them for the agreed time and that a log trail can be retrieved. | The logging register with its last review date.; The two retrieved log trails, with learner names removed.; The access list export for AI log data. | Not audited |  |  |
| A.7.2 | Data for development and enhancement of AI system | Is the control operating? Check: Show that data used to build or improve AI systems was approved, limited, protected and deleted on time, and that suppliers do not train on school data. | The extract approvals with dates.; The field comparison and search results for the latest extract.; Screenshots of the AI-02 and AI-04 training settings, dated within the audit window. | Not audited |  |  |
| A.7.3 | Acquisition of data | Is the control operating? Check: Show that every dataset used by an AI system has an approved acquisition record and that supplier feeds carry only the agreed fields. | The AI data register export, dated within the audit window.; Completed acquisition forms with approval signatures.; The redacted sample feed record and field comparison.; The parent notice and its send log. | Not audited |  |  |
| A.7.4 | Quality of data for AI systems | Is the control operating? Check: Show that the data feeding AI-01 and AI-05 meets its written quality thresholds and that faults are corrected at source. | The register completion and marks timeliness reports.; The AI-05 data quality query output.; The flag sample worksheet signed by the tester.; The data fault log extract. | Not audited |  |  |
| A.7.5 | Data provenance | Is the control operating? Check: Show that AI-05 data and models can be traced end to end and that supplier provenance statements are on file. | The provenance log extract.; The checksum comparison output.; The learner trace worksheet signed by the tester.; Supplier provenance statements or dated request emails. | Not audited |  |  |
| A.7.6 | Data preparation | Is the control operating? Check: Show that AI-02 uploads carry no learner names and that AI-05 data is prepared by the written method with the key held apart. | The essay sample worksheet signed by the tester.; The script and procedure comparison.; A screenshot of the key folder access list.; The overlap query output. | Not audited |  |  |
| A.8.2 | System documentation and information for users | Is the control operating? Check: Show that every AI system in use has a current user guide, that point-of-use notices are in place, and that users understand the key limits. | The set of current user guides with version dates.; Screenshots of the AI-03 and AI-05 notices.; The read record report.; Interview notes signed by the tester. | Not audited |  |  |
| A.8.3 | External reporting | Is the control operating? Check: Show that the AI concerns route works end to end and that reports are handled on time and passed to the AI working group. | The test submissions and their acknowledgements.; The AI concerns log extract with response times.; Screenshots of the three links.; The AI working group minute reference. | Not audited |  |  |
| A.8.4 | Communication of incidents | Is the control operating? Check: Show that the plan is current and that the school can tell the right people within the set times. | The current plan with its approval.; Exercise notes with timings, signed by the tester.; The drafted POTRAZ notice and parent message.; The AI incident log extract. | Not audited |  |  |
| A.8.5 | Information for interested parties | Is the control operating? Check: Show that every duty to inform an outside party about AI is in the register and was met on time. | The register export.; Sent items or receipts for each duty met.; The tester's comparison of the register and the inventory.; The governors' minute references. | Not audited |  |  |
| A.9.2 | Processes for responsible use of AI systems | Is the control operating? Check: Show that AI systems are used through their written processes and that human decisions are recorded. | The set of written use processes.; The AI-02 and AI-01 sample worksheets.; Redacted AI-06 case files.; Interview notes signed by the tester. | Not audited |  |  |
| A.9.3 | Objectives for responsible use of AI system | Is the control operating? Check: Show that responsible use objectives are set, measured and reported, and that missed targets lead to action. | The objectives register.; The recalculated AI-01 flag rate table.; The governors' report with the source data comparison.; AI working group minutes showing actions and the yearly review. | Not audited |  |  |
| A.9.4 | Intended use of the AI system | Is the control operating? Check: Show that each AI system is used only for its approved purpose and that unapproved features are switched off. | The inventory export.; The AI-02 and coursework comparison, signed by the exams officer.; Screenshots of the AI-03 test conversation.; The supplier console feature list. | Not audited |  |  |
| A.10.2 | Allocating responsibilities | Is the control operating? Check: Show that every AI system has an agreed responsibility matrix and that tasks are carried out by the party it names. | The responsibility matrices.; Supplier acknowledgements.; The request and update trace notes signed by the tester. | Not audited |  |  |
| A.10.3 | Suppliers | Is the control operating? Check: Show that every AI supplier was checked against the school's requirements and that contract terms and supplier behaviour match them. | Completed questionnaires with scoring.; The contract clause checklist for each supplier.; Model change notices and the release note comparison.; Purchase orders with questionnaire dates. | Not audited |  |  |
| A.10.4 | Customers | Is the control operating? Check: Show that people who receive AI or AI output from the school are told what they need and can raise problems. | The recipient record.; Screenshots of the parent summary and the AI-03 test conversation.; The AI-05 opt-out comparison.; Parent feedback session notes and action list. | Not audited |  |  |

## Summary

*Audit findings summary*

| Finding | Clauses | Annex A | Total |
| --- | --- | --- | --- |
| Conforms | 5 | 0 | 5 |
| Minor NC | 1 | 0 | 1 |
| Major NC | 0 | 0 | 0 |
| Observation | 0 | 0 | 0 |
| Not audited | 21 | 38 | 59 |
| Total | 27 | 38 | 65 |
