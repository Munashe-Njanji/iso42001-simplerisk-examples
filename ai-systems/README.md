# AI system inventory

*Example Academy · ISO/IEC 42001:2023 A.4.2, A.5, A.9.4 · [back to README](../README.md)*

Every AI system the school uses, builds or has assessed. An entry is added before a system is bought, piloted or built, and the impact assessment is linked here. Owners confirm their entries each term.

| ID | System | School's role | Owner | Impact level | Status |
| --- | --- | --- | --- | --- | --- |
| AI-01 | Learner progress early-warning analytics | AI customer and user | Deputy head (academic) | High | In use |
| AI-02 | AI marking and feedback assistant | AI customer and user | Deputy head (academic) | High | Pilot |
| AI-03 | Website enquiry chatbot | AI customer and user | Bursar | Medium | In use |
| AI-04 | Staff generative AI assistant | AI customer and user | Head of IT | Medium | In use |
| AI-05 | Library reading recommender | AI producer and provider | Head of IT | Low | In development |
| AI-06 | AI-writing indicator in the plagiarism checker | AI customer and user | Deputy head (academic) | High | In use, with restrictions |
| AI-07 | Facial recognition attendance (proposed) | Would be AI customer and user | Headteacher | Very High | Rejected after impact assessment |

## AI-01

### Learner progress early-warning analytics

| Field | Entry |
| --- | --- |
| Purpose | Flags learners who may be falling behind, from marks, attendance and homework completion, so form tutors can offer support early. |
| Type of AI | Predictive analytics (supplier model inside the student information system) |
| School's role | AI customer and user (supplier is the AI provider) |
| Supplier | Student information system supplier |
| Users | Form tutors, heads of year, deputy head (academic) |
| People affected | All learners (about 600), indirectly their parents |
| Data used | Marks, attendance, homework completion, year group. No health or SEN fields are fed in. |
| Decision role | Advisory. A flag starts a conversation; it never decides sets, sanctions or reports on its own. |
| Owner | Deputy head (academic) |
| Impact level | High |
| Status | In use |
| Impact assessment | [IA-01](impact-assessments/IA-01.md), reviewed: once a year, or on any model or data change |

## AI-02

### AI marking and feedback assistant

| Field | Entry |
| --- | --- |
| Purpose | Suggests a mark band and written feedback for internal coursework and essays against the department's rubric. |
| Type of AI | Generative AI (large language model through a supplier's education product) |
| School's role | AI customer and user |
| Supplier | Education feedback tool supplier |
| Users | Teachers in English, history and geography (pilot) |
| People affected | Learners in Forms 3 and 4 whose work is marked |
| Data used | Learner essays with names removed, the rubric, teacher comments. |
| Decision role | Advisory. The teacher reads every script and sets the final mark. Not used for any external exam (Cambridge or ZIMSEC) or for coursework submitted to an exam board. |
| Owner | Deputy head (academic) |
| Impact level | High |
| Status | Pilot |
| Impact assessment | [IA-02](impact-assessments/IA-02.md), reviewed: end of the pilot term, then once a year |

## AI-03

### Website enquiry chatbot

| Field | Entry |
| --- | --- |
| Purpose | Answers common questions from parents and applicants (term dates, fees process, admissions steps, uniform) and hands over to the office. |
| Type of AI | Generative AI chatbot limited to the school's own published pages |
| School's role | AI customer and user |
| Supplier | Website chatbot supplier |
| Users | Parents, applicants, members of the public |
| People affected | Website visitors |
| Data used | Published school pages; chat text typed by visitors (kept 30 days). |
| Decision role | Information only. It cannot take payments, change records or promise places. |
| Owner | Bursar |
| Impact level | Medium |
| Status | In use |
| Impact assessment | [IA-03](impact-assessments/IA-03.md), reviewed: once a year, or when the supplier changes the model |

## AI-04

### Staff generative AI assistant

| Field | Entry |
| --- | --- |
| Purpose | Helps staff draft lesson plans, worksheets, letters and summaries under the generative AI acceptable use rules. |
| Type of AI | General-purpose generative AI (education or business licence with training on prompts switched off) |
| School's role | AI customer and user |
| Supplier | Generative AI assistant supplier |
| Users | All teaching and support staff (about 55) |
| People affected | Indirectly learners and parents who receive the material |
| Data used | Staff prompts. Learner personal data must not be entered. |
| Decision role | Drafting help only. Staff check and own everything they send or teach. |
| Owner | Head of IT |
| Impact level | Medium |
| Status | In use |
| Impact assessment | [IA-04](impact-assessments/IA-04.md), reviewed: once a year |

## AI-05

### Library reading recommender

| Field | Entry |
| --- | --- |
| Purpose | Suggests library books matched to a learner's reading age and past borrowing. |
| Type of AI | Small machine learning model built in-house by the IT team |
| School's role | AI producer and provider (built and run by the school) |
| Supplier | None (in-house; open-source libraries) |
| Users | Librarian, English teachers, learners in Forms 1 and 2 |
| People affected | Learners in Forms 1 and 2 |
| Data used | Borrowing history and reading-age test scores, pseudonymised for training. |
| Decision role | Suggestions only. Learners choose freely. |
| Owner | Head of IT |
| Impact level | Low |
| Status | In development |
| Impact assessment | [IA-05](impact-assessments/IA-05.md), reviewed: before deployment, then once a year |

## AI-06

### AI-writing indicator in the plagiarism checker

| Field | Entry |
| --- | --- |
| Purpose | Shows a likelihood that submitted work was written by AI, beside the similarity report. |
| Type of AI | Classifier supplied inside the learning platform's plagiarism checker |
| School's role | AI customer and user |
| Supplier | Learning platform supplier |
| Users | Teachers, heads of department |
| People affected | Learners submitting work online (Forms 3 to 6) |
| Data used | Submitted assignments. |
| Decision role | Indicator only. Never sole evidence of misconduct; a conversation with the learner and other evidence are required. |
| Owner | Deputy head (academic) |
| Impact level | High |
| Status | In use, with restrictions |
| Impact assessment | [IA-06](impact-assessments/IA-06.md), reviewed: each term during the first year |

## AI-07

### Facial recognition attendance (proposed)

| Field | Entry |
| --- | --- |
| Purpose | Proposed by a supplier to record attendance at the gate by camera. |
| Type of AI | Biometric recognition |
| School's role | Would be AI customer and user |
| Supplier | Proposing supplier |
| Users | Not adopted |
| People affected | Would be all learners and staff |
| Data used | Would be facial images (biometric data under the Cyber and Data Protection Act). |
| Decision role | Not adopted. The impact assessment found the harm to learners outweighed the benefit, and card or register attendance works. |
| Owner | Headteacher |
| Impact level | Very High |
| Status | Rejected after impact assessment |
| Impact assessment | [IA-07](impact-assessments/IA-07.md), reviewed: only if a new proposal is made |

The same inventory, with formulas and drop-down lists, is in the [AI System Inventory workbook](../toolkit/5.%20AI%20System%20Inventory/AI%20System%20Inventory.md).
