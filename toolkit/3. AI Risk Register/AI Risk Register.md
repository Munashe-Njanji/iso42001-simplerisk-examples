# AI Risk Register

*Example Academy · ISO/IEC 42001:2023 AIMS toolkit · illustrative data for a fictional school.*

Excel version, with formulas, drop-down lists and summary sheets: [AI Risk Register.xlsx](AI%20Risk%20Register.xlsx). Values below are the workbook's calculated results.

## How to use

- **Purpose:** Holds every AI risk at Example Academy with its inherent and residual score, owner and treatment.
- **Sheets:** Register: 64 risks (38 linked to the Annex A examples plus 26 more school scenarios). Summary: counts by level and by Annex C reference. Scales: the scoring scales.
- **Scoring:** Likelihood and impact from 1 to 5. Score = likelihood × impact. Residual = score × (1 − mitigation %), rounded. Bands: 1-4 Low, 5-9 Medium, 10-16 High, 17-25 Very High.
- **How to fill in:** Edit the shaded cells. Scores, levels and residuals calculate themselves.
- **Link to SimpleRisk:** Each risk ID matches a risk in SimpleRisk; the control column is the Control Number on the risk.

## Register

| ID | Risk | Category | AI systems | Source | Annex C reference | Likelihood (1-5) | Impact (1-5) | Score | Level | Control | Mitigation % | Residual | Residual level | Owner | Treatment | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AIR-001 | AI is used without agreed limits, so staff decide case by case | AI governance | AI-01;AI-02;AI-03;AI-04;AI-05;AI-06 | People | C.2.1 Accountability | 4 | 4 | 16 | High | A.2.2 | 30% | 11 | High | Deputy head (academic) | Mitigate | Open |
| AIR-002 | School policies give conflicting directions on AI use | AI governance | AI-01;AI-02;AI-03;AI-04;AI-05;AI-06 | Process | C.2.1 Accountability | 3 | 3 | 9 | Medium | A.2.3 | 35% | 6 | Medium | Deputy head (academic) | Mitigate | Open |
| AIR-003 | The AI policy falls behind the tools and uses actually in place | AI governance | AI-02;AI-04;AI-06;AI-07 | Process | C.3.1 Complexity of environment | 3 | 3 | 9 | Medium | A.2.4 | 40% | 5 | Medium | Deputy head (academic) | Mitigate | Open |
| AIR-004 | Nobody is clearly answerable when an AI system causes a problem | AI governance | AI-01;AI-02;AI-03;AI-04;AI-05;AI-06 | People | C.2.1 Accountability | 3 | 4 | 12 | High | A.3.2 | 45% | 7 | Medium | Headteacher | Mitigate | Open |
| AIR-005 | Concerns about AI harm to learners go unreported or unanswered | AI safety and welfare | AI-01;AI-02;AI-03;AI-04;AI-06 | People | C.2.9 Safety | 4 | 4 | 16 | High | A.3.3 | 25% | 12 | High | Deputy head (academic) | Mitigate | Open |
| AIR-006 | Resources an AI system depends on are unknown until they fail | AI operations | AI-01;AI-02;AI-03;AI-04;AI-05;AI-06 | Process | C.3.6 System life cycle issues | 3 | 3 | 9 | Medium | A.4.2 | 30% | 6 | Medium | Head of IT | Mitigate | Open |
| AIR-007 | Learner data feeds AI systems without a clear record of what, why and for how long | AI data | AI-01;AI-02;AI-05;AI-06 | System | C.2.3 Availability and quality of training and test data | 3 | 4 | 12 | High | A.4.3 | 35% | 8 | Medium | Data protection lead | Mitigate | Open |
| AIR-008 | AI tools and settings are undocumented, so systems cannot be rebuilt or safely changed | AI operations | AI-05;AI-02;AI-03 | System | C.2.6 Maintainability | 3 | 2 | 6 | Medium | A.4.4 | 40% | 4 | Low | Head of IT | Mitigate | Open |
| AIR-009 | AI systems fail at critical times because computing and connectivity limits are not planned for | AI operations | AI-01;AI-02;AI-03;AI-04;AI-05;AI-06 | System | C.3.5 System hardware issues | 3 | 3 | 9 | Medium | A.4.5 | 50% | 5 | Medium | Head of IT | Mitigate | Open |
| AIR-010 | Staff lack the skills to use and oversee AI, and key knowledge sits with one person | AI people and skills | AI-01;AI-02;AI-04;AI-05;AI-06 | People | C.2.2 AI expertise | 4 | 3 | 12 | High | A.4.6 | 25% | 9 | Medium | Deputy head (academic) | Mitigate | Open |
| AIR-011 | AI systems are adopted or changed without their impact on learners being assessed | AI impact | AI-01;AI-02;AI-03;AI-04;AI-05;AI-06;AI-07 | Process | C.3.3 Level of automation | 3 | 4 | 12 | High | A.5.2 | 45% | 7 | Medium | Deputy head (academic) | Mitigate | Open |
| AIR-012 | Impact assessment results are lost, incomplete or out of date | AI impact | AI-01;AI-02;AI-03;AI-04;AI-05;AI-06;AI-07 | Process | C.2.11 Transparency and explainability | 2 | 3 | 6 | Medium | A.5.3 | 50% | 3 | Low | Data protection lead | Mitigate | Open |
| AIR-013 | An AI system treats some groups of learners unfairly and no one notices | AI fairness | AI-01;AI-02;AI-05;AI-06;AI-07 | System | C.2.5 Fairness | 4 | 5 | 20 | Very High | A.5.4 | 40% | 12 | High | Deputy head (academic) | Mitigate | Open |
| AIR-014 | The school's AI use has wider effects on learning, access and the environment that are never considered | AI impact | AI-02;AI-03;AI-04;AI-07 | External | C.2.4 Environmental impact | 2 | 3 | 6 | Medium | A.5.5 | 20% | 5 | Medium | Headteacher | Mitigate | Open |
| AIR-015 | AI-05 is built to whatever works technically, with no agreed responsible goals | AI development | AI-05;AI-01;AI-02 | Process | C.2.5 Fairness | 3 | 3 | 9 | Medium | A.6.1.2 | 25% | 7 | Medium | Head of IT | Mitigate | Open |
| AIR-016 | AI-05 moves from idea to live use without defined stages or an independent sign-off | AI development | AI-05 | Process | C.3.6 System life cycle issues | 4 | 3 | 12 | High | A.6.1.3 | 35% | 8 | Medium | Head of IT | Mitigate | Open |
| AIR-017 | AI systems are adopted or built without written requirements, so nobody can say whether they are fit for purpose | AI acquisition and development | AI-01;AI-02;AI-03;AI-05 | Process | C.3.7 Technology readiness | 2 | 3 | 6 | Medium | A.6.2.2 | 40% | 4 | Low | Deputy head (academic) | Mitigate | Open |
| AIR-018 | AI-05 design choices are not written down, so the system cannot be reviewed, fixed or handed over | AI development | AI-05;AI-01;AI-02 | People | C.2.6 Maintainability | 4 | 2 | 8 | Medium | A.6.2.3 | 30% | 6 | Medium | Head of IT | Mitigate | Open |
| AIR-019 | AI systems are trusted without evidence that they work on the school's own learners and work | AI performance | AI-01;AI-02;AI-05;AI-06 | System | C.2.8 Robustness | 4 | 5 | 20 | Very High | A.6.2.4 | 20% | 16 | High | Deputy head (academic) | Mitigate | Open |
| AIR-020 | An AI system or new AI feature goes live without checks, with the wrong access or settings | AI operations | AI-01;AI-02;AI-03;AI-05 | External | C.3.1 Complexity of environment | 3 | 4 | 12 | High | A.6.2.5 | 30% | 8 | Medium | Head of IT | Mitigate | Open |
| AIR-021 | AI systems drift or fail in use and nobody notices until a learner or parent is affected | AI operations | AI-01;AI-02;AI-03;AI-05;AI-06 | System | C.3.4 Risk sources related to machine learning | 4 | 3 | 12 | High | A.6.2.6 | 25% | 9 | Medium | Deputy head (academic) | Mitigate | Open |
| AIR-022 | Staff, governors and auditors cannot find accurate technical information about the AI systems in use | AI transparency | AI-01;AI-02;AI-03;AI-04;AI-05;AI-06 | Process | C.2.11 Transparency and explainability | 3 | 2 | 6 | Medium | A.6.2.7 | 35% | 4 | Low | Head of IT | Mitigate | Open |
| AIR-023 | The school cannot reconstruct what an AI system output, or what a teacher did with it, when a decision is challenged | AI accountability | AI-01;AI-02;AI-03;AI-05;AI-06 | System | C.2.1 Accountability | 3 | 4 | 12 | High | A.6.2.8 | 40% | 7 | Medium | Head of IT | Mitigate | Open |
| AIR-024 | Children's data is used to build or improve AI systems without proper limits, consent or deletion | AI data management | AI-05;AI-02;AI-04 | People | C.2.7 Privacy | 3 | 4 | 12 | High | A.7.2 | 50% | 6 | Medium | Data protection lead | Mitigate | Open |
| AIR-025 | Learner data is reused for AI without a recorded source or lawful basis | AI data management | AI-01;AI-02;AI-05 | Process | C.2.7 Privacy | 3 | 3 | 9 | Medium | A.7.3 | 35% | 6 | Medium | Head of IT | Mitigate | Open |
| AIR-026 | Incomplete or late school data drives wrong AI flags and suggestions | AI data management | AI-01;AI-02;AI-05 | System | C.2.3 Availability and quality of training and test data | 4 | 3 | 12 | High | A.7.4 | 25% | 9 | Medium | Head of IT | Mitigate | Open |
| AIR-027 | The school cannot trace which data built an AI model or where a learner's data went | AI data management | AI-01;AI-02;AI-05;AI-06 | Process | C.3.6 System life cycle issues | 3 | 2 | 6 | Medium | A.7.5 | 40% | 4 | Low | Head of IT | Mitigate | Open |
| AIR-028 | Poorly prepared data exposes learner identity or skews AI results | AI data management | AI-02;AI-05 | People | C.3.4 Risk sources related to machine learning | 4 | 3 | 12 | High | A.7.6 | 35% | 8 | Medium | Head of IT | Mitigate | Open |
| AIR-029 | Users misread AI output because nobody told them its limits | AI transparency | AI-01;AI-02;AI-03;AI-04;AI-05;AI-06 | People | C.2.2 AI expertise | 4 | 4 | 16 | High | A.8.2 | 30% | 11 | High | Deputy head (academic) | Mitigate | Open |
| AIR-030 | Families have no clear way to report harm from the school's AI, so problems stay hidden | AI transparency | AI-01;AI-02;AI-03;AI-05;AI-06 | Process | C.3.2 Lack of transparency and explainability | 3 | 4 | 12 | High | A.8.3 | 45% | 7 | Medium | Data protection lead | Mitigate | Open |
| AIR-031 | An AI incident is handled quietly or late, and affected families are not told | AI incident management | AI-01;AI-02;AI-03;AI-04;AI-05;AI-06 | System | C.2.10 Security | 2 | 5 | 10 | High | A.8.4 | 40% | 6 | Medium | Head of IT | Mitigate | Open |
| AIR-032 | The school misses a duty to inform an exam board, regulator or governors about its AI use | AI governance | AI-01;AI-02;AI-03;AI-04;AI-06 | External | C.2.1 Accountability | 2 | 4 | 8 | Medium | A.8.5 | 50% | 4 | Low | Data protection lead | Mitigate | Open |
| AIR-033 | AI output is acted on without the human check the school promised | AI use | AI-01;AI-02;AI-04;AI-06 | People | C.3.3 Level of automation | 4 | 3 | 12 | High | A.9.2 | 35% | 8 | Medium | Deputy head (academic) | Mitigate | Open |
| AIR-034 | AI use drifts from the school's values because nobody measures it | AI use | AI-01;AI-02;AI-04;AI-06 | Process | C.2.5 Fairness | 3 | 3 | 9 | Medium | A.9.3 | 25% | 7 | Medium | Deputy head (academic) | Mitigate | Open |
| AIR-035 | AI systems are used for purposes the school never assessed, including sensitive ones | AI use | AI-01;AI-02;AI-03;AI-04;AI-06;AI-07 | People | C.2.9 Safety | 3 | 4 | 12 | High | A.9.4 | 40% | 7 | Medium | Deputy head (academic) | Mitigate | Open |
| AIR-036 | Nobody owns a task that falls between the school and an AI supplier | Third-party AI | AI-01;AI-02;AI-03;AI-04;AI-05;AI-06 | External | C.3.1 Complexity of environment | 3 | 3 | 9 | Medium | A.10.2 | 50% | 5 | Medium | Head of IT | Mitigate | Open |
| AIR-037 | An AI supplier changes, reuses or exposes school data in ways the school never agreed | Third-party AI | AI-01;AI-02;AI-03;AI-04;AI-06;AI-07 | External | C.2.6 Maintainability | 4 | 4 | 16 | High | A.10.3 | 30% | 11 | High | Bursar | Mitigate | Open |
| AIR-038 | Learners, parents or the public rely on AI the school provides without knowing its limits | AI transparency | AI-02;AI-03;AI-04;AI-05 | Process | C.2.11 Transparency and explainability | 2 | 3 | 6 | Medium | A.10.4 | 55% | 3 | Low | Deputy head (academic) | Mitigate | Open |
| AIR-039 | Learners submit generative AI work as their own in internal assessments | Academic integrity | AI-04 | People | C.3.3 Level of automation | 4 | 3 | 12 | High | A.9.2 | 35% | 8 | Medium | Deputy head (academic) | Mitigate | Open |
| AIR-040 | A supplier switches on a new AI feature in an update without telling the school | Supplier | AI-01 | External | C.3.6 System life cycle issues | 4 | 3 | 12 | High | A.10.3 | 30% | 8 | Medium | Head of IT | Mitigate | Open |
| AIR-041 | The chatbot gives a parent wrong fee or admission information | Accuracy | AI-03 | System | C.2.8 Robustness | 3 | 3 | 9 | Medium | A.8.2 | 30% | 6 | Medium | Bursar | Mitigate | Open |
| AIR-042 | A staff member pastes a learner's welfare notes into a generative AI tool | Privacy | AI-04 | People | C.2.7 Privacy | 3 | 4 | 12 | High | A.9.2 | 35% | 8 | Medium | Data protection lead | Mitigate | Open |
| AIR-043 | The AI-writing indicator leads to an unfair misconduct finding | Fairness | AI-06 | System | C.2.5 Fairness | 3 | 5 | 15 | High | A.5.4 | 40% | 9 | Medium | Deputy head (academic) | Mitigate | Open |
| AIR-044 | The early-warning model drifts after a change to the marking scheme | Performance | AI-01 | System | C.3.4 Risk sources related to machine learning | 3 | 3 | 9 | Medium | A.6.2.6 | 25% | 7 | Medium | Deputy head (academic) | Mitigate | Open |
| AIR-045 | Prompt injection makes the chatbot produce offensive content | Security | AI-03 | External | C.2.10 Security | 2 | 4 | 8 | Medium | A.6.2.4 | 20% | 6 | Medium | Head of IT | Mitigate | Open |
| AIR-046 | The only person who understands AI-05 leaves the school | Maintainability | AI-05 | People | C.2.6 Maintainability | 3 | 3 | 9 | Medium | A.6.2.7 | 35% | 6 | Medium | Head of IT | Mitigate | Open |
| AIR-047 | Teachers stop reading scripts closely because AI suggestions are usually right | Human oversight | AI-02 | People | C.3.3 Level of automation | 3 | 4 | 12 | High | A.9.3 | 25% | 9 | Medium | Heads of department | Mitigate | Open |
| AIR-048 | Parents learn of AI use from the press, not from the school | Transparency | AI-01 | Process | C.2.11 Transparency and explainability | 2 | 4 | 8 | Medium | A.8.5 | 50% | 4 | Low | Headteacher | Mitigate | Open |
| AIR-049 | A supplier's cloud outage stops AI-assisted reporting at report time | Availability | AI-02 | External | C.3.5 System hardware issues | 2 | 2 | 4 | Low | A.4.5 | 50% | 2 | Low | Head of IT | Mitigate | Open |
| AIR-050 | Exam board rules on AI change and the school's practice falls behind | Compliance | AI-02 | External | C.3.1 Complexity of environment | 3 | 4 | 12 | High | A.2.3 | 35% | 8 | Medium | Exams officer | Mitigate | Open |
| AIR-051 | The early-warning model scores mid-year joiners badly because their history is short | Fairness | AI-01 | System | C.2.3 Availability and quality of training and test data | 3 | 3 | 9 | Medium | A.7.4 | 25% | 7 | Medium | Deputy head (academic) | Mitigate | Open |
| AIR-052 | A learner's name or candidate number is left in an essay sent to the marking assistant | Privacy | AI-02 | People | C.2.7 Privacy | 3 | 3 | 9 | Medium | A.7.6 | 35% | 6 | Medium | Heads of department | Mitigate | Open |
| AIR-053 | The marking assistant's feedback uses examples that do not fit learners' lives in Zimbabwe | Bias | AI-02 | System | C.2.5 Fairness | 3 | 2 | 6 | Medium | A.6.2.4 | 20% | 5 | Medium | Heads of department | Mitigate | Open |
| AIR-054 | A safeguarding disclosure typed into the chatbot is not passed to a person | Safeguarding | AI-03 | System | C.2.9 Safety | 1 | 5 | 5 | Medium | A.6.2.4 | 20% | 4 | Low | Bursar | Mitigate | Open |
| AIR-055 | The chatbot keeps visitors' chat text longer than the privacy notice says | Privacy | AI-03 | Process | C.2.7 Privacy | 2 | 3 | 6 | Medium | A.7.3 | 35% | 4 | Low | Data protection lead | Mitigate | Open |
| AIR-056 | AI-drafted worksheets contain made-up facts that are taught as true | Accuracy | AI-04 | People | C.2.8 Robustness | 3 | 3 | 9 | Medium | A.9.2 | 35% | 6 | Medium | Heads of department | Mitigate | Open |
| AIR-057 | Staff use personal accounts on public AI tools when the school licence is slow or down | Shadow AI | AI-04 | People | C.3.1 Complexity of environment | 3 | 3 | 9 | Medium | A.9.4 | 40% | 5 | Medium | Head of IT | Mitigate | Open |
| AIR-058 | Pseudonymised borrowing data for the reading recommender is re-identified | Privacy | AI-05 | System | C.2.7 Privacy | 2 | 3 | 6 | Medium | A.7.6 | 35% | 4 | Low | Head of IT | Mitigate | Open |
| AIR-059 | The reading recommender keeps suggesting the same narrow set of books | Fairness | AI-05 | System | C.3.4 Risk sources related to machine learning | 3 | 2 | 6 | Medium | A.6.2.6 | 25% | 5 | Medium | Librarian | Mitigate | Open |
| AIR-060 | The open-source library used by the recommender has a known security flaw | Security | AI-05 | External | C.2.10 Security | 2 | 3 | 6 | Medium | A.4.4 | 40% | 4 | Low | Head of IT | Mitigate | Open |
| AIR-061 | Learners see their AI-writing score and feel accused | Trust | AI-06 | Process | C.3.2 Lack of transparency and explainability | 2 | 3 | 6 | Medium | A.8.2 | 30% | 4 | Low | Deputy head (academic) | Mitigate | Open |
| AIR-062 | A parent asks why the school flagged their child and the school cannot explain the reason | Transparency | AI-01 | Process | C.2.11 Transparency and explainability | 3 | 3 | 9 | Medium | A.8.5 | 50% | 5 | Medium | Deputy head (academic) | Mitigate | Open |
| AIR-063 | A new supplier proposal for biometric or emotion-sensing AI is trialled before any assessment | Governance | AI-07 | External | C.3.7 Technology readiness | 2 | 5 | 10 | High | A.5.2 | 45% | 6 | Medium | Headteacher | Mitigate | Open |
| AIR-064 | AI tool use grows the school's energy and cost footprint unnoticed | Environmental impact | AI-04 | Process | C.2.4 Environmental impact | 2 | 2 | 4 | Low | A.4.5 | 50% | 2 | Low | Bursar | Mitigate | Open |

## Summary

*AI risk summary*

| Level | Inherent | Residual |
| --- | --- | --- |
| Low | 2 | 15 |
| Medium | 34 | 43 |
| High | 26 | 6 |
| Very High | 2 | 0 |
| Total | 64 | 64 |

| Annex C reference | Risks | Average inherent score |
| --- | --- | --- |
| C.2.1 Accountability | 5 | 11.4 |
| C.2.2 AI expertise | 2 | 14 |
| C.2.3 Availability and quality of training and test data | 3 | 11 |
| C.2.4 Environmental impact | 2 | 5 |
| C.2.5 Fairness | 5 | 11.8 |
| C.2.6 Maintainability | 4 | 9.8 |
| C.2.7 Privacy | 6 | 9 |
| C.2.8 Robustness | 3 | 12.7 |
| C.2.9 Safety | 3 | 11 |
| C.2.10 Security | 3 | 8 |
| C.2.11 Transparency and explainability | 5 | 7 |
| C.3.1 Complexity of environment | 5 | 10.2 |
| C.3.2 Lack of transparency and explainability | 2 | 9 |
| C.3.3 Level of automation | 4 | 12 |
| C.3.4 Risk sources related to machine learning | 4 | 9.8 |
| C.3.5 System hardware issues | 2 | 6.5 |
| C.3.6 System life cycle issues | 4 | 9.8 |
| C.3.7 Technology readiness | 2 | 8 |

## Scales

| Level | Likelihood | Impact |
| --- | --- | --- |
| 1 | Not expected in the next three years | Minor inconvenience; no effect on any learner's progress or record |
| 2 | Could happen once in three years | Small, quickly corrected effect on a few people |
| 3 | Could happen once a year | Noticeable effect on a group, or a complaint |
| 4 | Could happen each term | Unfair outcome for learners, personal data exposed, or a report to POTRAZ |
| 5 | Expected to happen often | Serious harm to a learner, legal action or lasting loss of trust |
