# Data Quality and Provenance Register

*Example Academy · ISO/IEC 42001:2023 AIMS toolkit · illustrative data for a fictional school.*

Excel version, with formulas, drop-down lists and summary sheets: [Data Quality and Provenance Register.xlsx](Data%20Quality%20and%20Provenance%20Register.xlsx). Values below are the workbook's calculated results.

## How to use

- **Purpose:** Records every data set used to build, run or test an AI system, where it came from, its lawful basis and its measured quality (A.7.2 to A.7.6, A.4.3).
- **Sheets:** Register: one row per data set, with a completeness score, a quality status and a next-check date that calculate themselves. Summary: calculated.
- **Quality rule:** Completeness = complete records ÷ total records. Good at 98% or more, Review at 90% to 97%, Poor below 90%. A data set with no provenance record is Poor whatever its completeness.
- **How to fill in:** Update the counts and Last checked date each time the check runs. Next check is Last checked plus the check interval in days.
- **Law:** Lawful basis follows the Cyber and Data Protection Act [Chapter 12:07]; consent for children is given by a parent or guardian (s10, s26).

## Register

| ID | AI system | Data set | Source | Data owner | Lawful basis | Fields | Total records | Complete records | Provenance recorded | Last checked | Check every (days) | Retention | Completeness | Quality status | Next check | Issues |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DS-01 | AI-01 | Marks export | Student information system (school's own records) | Deputy head (academic) | Running the school (education duty); privacy notice | Learner ID, subject, assessment, mark | 600 | 588 | Yes | 2026-11-20 | 90 | Kept for the learner's time at school plus 7 years | 98% | Good | 2027-02-18 |  |
| DS-02 | AI-01 | Attendance export | Student information system | Deputy head (academic) | Running the school; privacy notice | Learner ID, date, session, code | 600 | 571 | Yes | 2026-11-20 | 90 | As above | 95% | Review | 2027-02-18 | Authorised medical absence not coded separately (see AIC-04) |
| DS-03 | AI-01 | Homework completion | Learning platform | Heads of department | Running the school; privacy notice | Learner ID, task, submitted Y/N | 600 | 522 | Yes | 2026-11-20 | 90 | Current year only | 87% | Poor | 2027-02-18 | Two departments record homework on paper |
| DS-04 | AI-02 | Pilot essays (names removed) | Learners' internal coursework | Heads of department | Parent consent for the pilot (s10, s26) | Essay text, rubric, teacher band | 162 | 162 | Yes | 2026-12-04 | 30 | Deleted by the supplier after 90 days | 1 | Good | 2027-01-03 |  |
| DS-05 | AI-03 | Published school pages | School website | Bursar | Public information | Page text and dates | 48 | 46 | Yes | 2026-12-01 | 30 | Until superseded | 96% | Review | 2026-12-31 | Two pages still show last year's dates |
| DS-06 | AI-03 | Chat transcripts | Website visitors | Bursar | Legitimate interest; banner notice | Chat text, time | 1240 | 1240 | Yes | 2026-12-01 | 30 | 30 days | 1 | Good | 2026-12-31 |  |
| DS-07 | AI-05 | Borrowing history (pseudonymised) | Library system | Librarian | Parent consent (s10, s26) | Pseudonym, book ID, date | 4180 | 4105 | Yes | 2026-11-28 | 90 | Two years rolling | 98% | Good | 2027-02-26 |  |
| DS-08 | AI-05 | Reading-age test scores | Reading test supplier report | English department | Parent consent (s10, s26) | Pseudonym, reading age, test date | 210 | 188 | No | 2026-11-28 | 90 | Two years rolling | 90% | Poor | 2027-02-26 | Supplier report does not state test version: provenance record to complete |
| DS-09 | AI-06 | Submitted assignments | Learning platform | Deputy head (academic) | Running the school; privacy notice | Assignment text, learner ID | 3900 | 3900 | Yes | 2026-12-02 | 90 | Current year plus one | 1 | Good | 2027-03-02 |  |

## Summary

*Data quality summary*

| Quality status | Data sets |
| --- | --- |
| Good | 5 |
| Review | 2 |
| Poor | 2 |

| Data sets without a provenance record | 1 |
| --- | --- |
| Average completeness | 96% |
