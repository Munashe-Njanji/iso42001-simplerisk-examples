# AI System Inventory

*Example Academy · ISO/IEC 42001:2023 AIMS toolkit · illustrative data for a fictional school.*

Excel version, with formulas, drop-down lists and summary sheets: [AI System Inventory.xlsx](AI%20System%20Inventory.xlsx). Values below are the workbook's calculated results.

## How to use

- **Purpose:** Lists every AI system Example Academy uses, builds or has assessed (ISO/IEC 42001:2023 A.4.2, A.9.4).
- **Sheets:** Inventory: one row per system. Summary: counts by status, role and impact level, calculated.
- **How to fill in:** Add a row before any AI system or AI feature is bought, piloted or built. Owners confirm their rows each term in the shaded Last confirmed column.

## Inventory

| ID | System | Purpose | Type of AI | School's role | Supplier | Users | People affected | Data used | Decision role | Owner | Impact level | Status | Impact assessment | Last confirmed |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AI-01 | Learner progress early-warning analytics | Flags learners who may be falling behind, from marks, attendance and homework completion, so form tutors can offer support early. | Predictive analytics (supplier model inside the student information system) | AI customer and user | Student information system supplier | Form tutors, heads of year, deputy head (academic) | All learners (about 600), indirectly their parents | Marks, attendance, homework completion, year group. No health or SEN fields are fed in. | Advisory. A flag starts a conversation; it never decides sets, sanctions or reports on its own. | Deputy head (academic) | High | In use | IA-01 | Term 1 |
| AI-02 | AI marking and feedback assistant | Suggests a mark band and written feedback for internal coursework and essays against the department's rubric. | Generative AI (large language model through a supplier's education product) | AI customer and user | Education feedback tool supplier | Teachers in English, history and geography (pilot) | Learners in Forms 3 and 4 whose work is marked | Learner essays with names removed, the rubric, teacher comments. | Advisory. The teacher reads every script and sets the final mark. Not used for any external exam (Cambridge or ZIMSEC) or for coursework submitted to an exam board. | Deputy head (academic) | High | Pilot | IA-02 | Term 1 |
| AI-03 | Website enquiry chatbot | Answers common questions from parents and applicants (term dates, fees process, admissions steps, uniform) and hands over to the office. | Generative AI chatbot limited to the school's own published pages | AI customer and user | Website chatbot supplier | Parents, applicants, members of the public | Website visitors | Published school pages; chat text typed by visitors (kept 30 days). | Information only. It cannot take payments, change records or promise places. | Bursar | Medium | In use | IA-03 | Term 1 |
| AI-04 | Staff generative AI assistant | Helps staff draft lesson plans, worksheets, letters and summaries under the generative AI acceptable use rules. | General-purpose generative AI (education or business licence with training on prompts switched off) | AI customer and user | Generative AI assistant supplier | All teaching and support staff (about 55) | Indirectly learners and parents who receive the material | Staff prompts. Learner personal data must not be entered. | Drafting help only. Staff check and own everything they send or teach. | Head of IT | Medium | In use | IA-04 | Term 1 |
| AI-05 | Library reading recommender | Suggests library books matched to a learner's reading age and past borrowing. | Small machine learning model built in-house by the IT team | AI producer and provider | None (in-house; open-source libraries) | Librarian, English teachers, learners in Forms 1 and 2 | Learners in Forms 1 and 2 | Borrowing history and reading-age test scores, pseudonymised for training. | Suggestions only. Learners choose freely. | Head of IT | Low | In development | IA-05 | Term 1 |
| AI-06 | AI-writing indicator in the plagiarism checker | Shows a likelihood that submitted work was written by AI, beside the similarity report. | Classifier supplied inside the learning platform's plagiarism checker | AI customer and user | Learning platform supplier | Teachers, heads of department | Learners submitting work online (Forms 3 to 6) | Submitted assignments. | Indicator only. Never sole evidence of misconduct; a conversation with the learner and other evidence are required. | Deputy head (academic) | High | In use, with restrictions | IA-06 | Term 1 |
| AI-07 | Facial recognition attendance (proposed) | Proposed by a supplier to record attendance at the gate by camera. | Biometric recognition | Would be AI customer and user | Proposing supplier | Not adopted | Would be all learners and staff | Would be facial images (biometric data under the Cyber and Data Protection Act). | Not adopted. The impact assessment found the harm to learners outweighed the benefit, and card or register attendance works. | Headteacher | Very High | Rejected after impact assessment | IA-07 | Term 1 |

## Summary

*Inventory summary*

| Impact level | Systems |
| --- | --- |
| Low | 1 |
| Medium | 2 |
| High | 3 |
| Very High | 1 |

| School's role | Systems |
| --- | --- |
| AI customer and user | 5 |
| AI producer and provider | 1 |
| Would be AI customer and user | 1 |

| Status | Systems |
| --- | --- |
| In use or pilot | 5 |
| In development | 1 |
| Rejected | 1 |
