# AI System Impact Assessment Register

*Example Academy · ISO/IEC 42001:2023 AIMS toolkit · illustrative data for a fictional school.*

Excel version, with formulas, drop-down lists and summary sheets: [AI System Impact Assessment Register.xlsx](AI%20System%20Impact%20Assessment%20Register.xlsx). Values below are the workbook's calculated results.

## How to use

- **Purpose:** Tracks the impact assessment of every AI system (ISO/IEC 42001:2023 clauses 6.1.4 and 8.4, A.5.2 to A.5.5).
- **Sheets:** Register: one row per assessment with its decision and review. Impacts: every impact rated before and after measures. Summary: calculated.
- **Scoring:** Severity and likelihood from 1 to 5. Score = severity × likelihood, banded as in the AI risk method.
- **How to fill in:** Add a row in Register for each new assessment and its impacts in Impacts. Shaded cells are inputs.

## Register

| ID | System | Name | Assessed | Assessed by | Impact level | Decision | Approved by | Next review | Impacts recorded |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| IA-01 | AI-01 | Learner progress early-warning analytics | Term 1, week 3 | Deputy head (academic) with the data protection lead and learning support lead | High | Approved for continued use with the measures above | Headteacher | Once a year, or on any model or data change | 5 |
| IA-02 | AI-02 | AI marking and feedback assistant | Term 2, week 1 (before the pilot) | Deputy head (academic) with heads of English, history and geography and the data protection lead | High | Approved as a one-term pilot in three subjects, internal work only | Headteacher | End of the pilot term, then once a year | 5 |
| IA-03 | AI-03 | Website enquiry chatbot | Term 1, week 6 | Bursar with the Head of IT and the data protection lead | Medium | Approved with the measures above | Headteacher | Once a year, or when the supplier changes the model | 4 |
| IA-04 | AI-04 | Staff generative AI assistant | Term 1, week 2 | Head of IT with the deputy head (academic) and the data protection lead | Medium | Approved for all staff on the school licence only | Headteacher | Once a year | 4 |
| IA-05 | AI-05 | Library reading recommender | Design stage, Term 2 | Head of IT with the librarian and the data protection lead | Low | Approved to build and test | Deputy head (academic) | Before deployment, then once a year | 3 |
| IA-06 | AI-06 | AI-writing indicator in the plagiarism checker | Term 1, week 4 | Deputy head (academic) with heads of department and the learning support lead | High | Use allowed only as an indicator, with the measures above | Headteacher | Each term during the first year | 3 |
| IA-07 | AI-07 | Facial recognition attendance (proposed) | Term 3 (supplier proposal) | Headteacher with the data protection lead, Head of IT and the learning support lead | Very High | Rejected | Headteacher, reported to the governing body | Only if a new proposal is made | 3 |

## Impacts

| Assessment | Area | Who | What could happen | Severity | Likelihood | Score | Level | Measures | Residual severity | Residual likelihood | Residual score | Residual level |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| IA-01 | Fairness | Learners with absences for medical or family reasons | Flagged repeatedly and seen as disengaged | 3 | 4 | 12 | High | Tutors record context; flags for authorised absence are reviewed by the head of year before any action | 2 | 2 | 4 | Low |
| IA-01 | Education outcome | Learners flagged in error | Labelled as weak, lowering teacher expectations | 3 | 3 | 9 | Medium | Flags are visible only to the tutor and head of year, never on reports; termly accuracy check | 2 | 2 | 4 | Low |
| IA-01 | Missed support | Learners not flagged | Struggling learners missed because staff trust the tool | 4 | 2 | 8 | Medium | Tool is a prompt, not a screen; tutors still do termly check-ins with every tutee | 3 | 1 | 3 | Low |
| IA-01 | Privacy | All learners | Profile built from records without parents knowing | 3 | 3 | 9 | Medium | Privacy notice updated; parents told what data feeds the tool and can object under s14 of the Cyber and Data Protection Act [Chapter 12:07] | 2 | 2 | 4 | Low |
| IA-01 | Autonomy | Learners and parents | Decision with significant effect made by the system alone | 4 | 2 | 8 | Medium | Policy bars any decision based solely on the flag (s25 of the Act); every action is a human decision recorded in the pastoral log | 2 | 1 | 2 | Low |
| IA-02 | Fairness | Second-language writers and learners with writing difficulties | Systematically lower suggested bands for the same ideas | 4 | 3 | 12 | High | Pilot compares AI bands with teacher bands by group; teacher sets every final mark; learning support lead reviews a sample | 3 | 2 | 6 | Medium |
| IA-02 | Education outcome | All marked learners | Generic or wrong feedback that misleads learners | 3 | 3 | 9 | Medium | Teacher edits feedback before release; learners can ask for a teacher-only re-mark | 2 | 2 | 4 | Low |
| IA-02 | Privacy | Marked learners | Essays used by the supplier to train its models | 3 | 3 | 9 | Medium | Contract bars training on school data; names removed before upload; data deleted after 90 days | 2 | 1 | 2 | Low |
| IA-02 | Integrity of assessment | Learners and the school | AI-assisted marks entering exam-board work | 5 | 2 | 10 | High | Tool blocked for exam-board coursework; exams officer checks entries each series | 5 | 1 | 5 | Medium |
| IA-02 | Teacher judgement | Teachers | Loss of professional marking skill over time | 2 | 3 | 6 | Medium | Each teacher marks one class set a term without the tool; moderation meetings continue | 2 | 2 | 4 | Low |
| IA-03 | Accuracy | Parents and applicants | Wrong fees, dates or entry rules acted on | 3 | 3 | 9 | Medium | Answers limited to published pages; every answer links its source page; office checks 20 chats a month | 2 | 2 | 4 | Low |
| IA-03 | Privacy | Visitors | Personal or learner details typed into the chat and kept | 3 | 3 | 9 | Medium | Banner asks visitors not to share personal details; chats deleted after 30 days; no login | 2 | 2 | 4 | Low |
| IA-03 | Transparency | Visitors | Visitor believes they are talking to a person | 2 | 3 | 6 | Medium | Chat opens by saying it is an automated assistant and offers the office contact | 1 | 1 | 1 | Low |
| IA-03 | Safeguarding | Learners or parents raising a concern | Disclosure of harm handled by a bot | 5 | 1 | 5 | Medium | Keywords hand over to the office at once with the safeguarding lead's contact; tested each term | 4 | 1 | 4 | Low |
| IA-04 | Privacy | Learners and parents | Personal data entered into the tool | 4 | 3 | 12 | High | School licence with training switched off; rule bans learner personal data; quarterly spot check of shared prompts | 3 | 2 | 6 | Medium |
| IA-04 | Accuracy | Learners | Errors or made-up facts in worksheets | 3 | 3 | 9 | Medium | Staff must check every output; heads of department sample materials termly | 2 | 2 | 4 | Low |
| IA-04 | Bias | Learners | Stereotyped examples or culturally narrow content | 3 | 3 | 9 | Medium | Training on spotting bias; heads of department review | 2 | 2 | 4 | Low |
| IA-04 | Intellectual property | The school and third parties | Copyright material reproduced in handouts | 2 | 2 | 4 | Low | Rules on checking sources and crediting material | 2 | 1 | 2 | Low |
| IA-05 | Fairness | Learners with low reading ages | Only ever shown easy books, narrowing choice | 2 | 3 | 6 | Medium | Mix in one stretch title and one librarian pick in every list; learners can browse freely | 1 | 2 | 2 | Low |
| IA-05 | Privacy | Learners | Borrowing history reveals sensitive interests | 3 | 2 | 6 | Medium | Training data pseudonymised; recommendations visible only to the learner and librarian | 2 | 1 | 2 | Low |
| IA-05 | Cold start | New learners | Poor suggestions with no history | 1 | 4 | 4 | Low | Default to librarian lists until five loans are recorded | 1 | 2 | 2 | Low |
| IA-06 | Fairness | Second-language writers | Higher false-positive scores for plain, formulaic writing | 4 | 3 | 12 | High | Score never sole evidence; academic misconduct procedure needs a conversation and other evidence | 3 | 2 | 6 | Medium |
| IA-06 | Due process | All learners | Sanction based on an unexplained score | 4 | 3 | 12 | High | Learner is told the concern and can show drafts and notes; appeal to the deputy head | 2 | 2 | 4 | Low |
| IA-06 | Trust | Learners and parents | Learners feel watched and distrusted | 3 | 3 | 9 | Medium | Policy published to learners and parents; termly review of how often scores led to action | 2 | 2 | 4 | Low |
| IA-07 | Privacy | All learners and staff | Collection of biometric data from children | 5 | 5 | 25 | Very High | No proportionate measure found; consent of every parent under s10, s12 and s26 of the Cyber and Data Protection Act [Chapter 12:07] would be needed and could not be freely given at a school gate | 5 | 5 | 25 | Very High |
| IA-07 | Fairness | Learners with darker skin tones or face coverings | Higher misrecognition rates leading to wrong absence marks | 4 | 3 | 12 | High | None that keeps the system | 4 | 3 | 12 | High |
| IA-07 | Security | All learners | Breach of a biometric database | 5 | 2 | 10 | High | None that keeps the system | 5 | 2 | 10 | High |

## Summary

*Impact summary*

| Assessment | Impacts | Highest score before | Highest score after |
| --- | --- | --- | --- |
| IA-01 | 5 | 12 | 4 |
| IA-02 | 5 | 12 | 6 |
| IA-03 | 4 | 9 | 4 |
| IA-04 | 4 | 12 | 6 |
| IA-05 | 3 | 6 | 2 |
| IA-06 | 3 | 12 | 6 |
| IA-07 | 3 | 25 | 25 |
