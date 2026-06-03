# AI risk assessment method

*Example Academy · ISO/IEC 42001:2023 clauses 6.1.1, 6.1.2 and 8.2 · [back to AIMS index](README.md)*

## When risks are assessed

- Before any new AI system is bought, piloted or built.
- After a major change: a new model version, new data fields, a new group of users.
- Each term for systems rated High or Very High, and once a year for all others.

## Risk sources considered

Each assessment works through the risk sources in ISO/IEC 42001 Annex C (C.3): complexity of the environment, lack of transparency and explainability, level of automation, machine learning issues, hardware issues, life cycle issues and technology readiness. It also checks the objectives in C.2, such as fairness, privacy, safety, robustness, accountability and transparency. ISO/IEC 23894:2023 gives further guidance.

## Scales

| Level | Likelihood | Impact |
| --- | --- | --- |
| 1 Very Low | Not expected in the next three years | Minor inconvenience; no effect on any learner's progress or record |
| 2 Low | Could happen once in three years | Small, quickly corrected effect on a few people |
| 3 Medium | Could happen once a year | Noticeable effect on a group, or a complaint to the school |
| 4 High | Could happen each term | Unfair outcome for learners, personal data exposed, or a report to POTRAZ |
| 5 Very High | Expected to happen often | Serious harm to a learner, legal action, or lasting loss of trust |

Score = likelihood × impact (1 to 25). Bands: 1 to 4 Low, 5 to 9 Medium, 10 to 16 High, 17 to 25 Very High.

## Acceptance criteria

| Band | Action | Who can accept |
| --- | --- | --- |
| Low | Accept; review yearly | System owner |
| Medium | Treat within the year or accept with a reason | AI governance lead |
| High | Treat this term | Headteacher approves the residual risk |
| Very High | Do not use until treated | Headteacher, reported to governors |

## Treatment options

Mitigate (add controls), avoid (do not use the system or the feature), share (contract terms with the supplier) or accept. Selected controls are checked against Annex A and recorded in the [Statement of Applicability](../docs/statement-of-applicability.md).

## Recording

Risks are entered in SimpleRisk with the Annex C reference and AI system ID in Additional Notes. The workbook copy is the [AI Risk Register](../toolkit/3.%20AI%20Risk%20Register/AI%20Risk%20Register.md).
