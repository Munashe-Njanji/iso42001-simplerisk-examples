# AI Supplier Register

*Example Academy · ISO/IEC 42001:2023 AIMS toolkit · illustrative data for a fictional school.*

Excel version, with formulas, drop-down lists and summary sheets: [AI Supplier Register.xlsx](AI%20Supplier%20Register.xlsx). Values below are the workbook's calculated results.

## How to use

- **Purpose:** Lists every supplier whose product includes AI, with due diligence status and the contract terms that matter for AI (A.10.2, A.10.3).
- **Sheets:** Register: one row per supplier with a due diligence score that calculates itself. Summary: calculated.
- **Scoring:** Each of the six checks scores 1 (yes) or 0 (no or unknown). Total out of 6. Below 4 needs the AI governance lead's approval to continue.
- **How to fill in:** Use the AI Supplier Due Diligence Questionnaire, then record the answers here.

## Register

| ID | Supplier | AI system | Contract owner | No training on school data | Model or feature change notice | Accuracy and fairness evidence | Incident notice within 72 hours | Data location stated | Deletion at contract end | Score (of 6) | Result | Review | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SUP-AI-01 | Student information system supplier | AI-01 | Bursar | 1 | 1 | 1 | 0 | 1 | 1 | 5 | Acceptable | Yearly | Ask for subgroup accuracy figures |
| SUP-AI-02 | Education feedback tool supplier | AI-02 | Deputy head (academic) | 1 | 1 | 0 | 1 | 1 | 1 | 5 | Acceptable | Each term (pilot) | No fairness testing shared yet |
| SUP-AI-03 | Website chatbot supplier | AI-03 | Bursar | 1 | 1 | 1 | 1 | 0 | 1 | 5 | Acceptable | Yearly | Hosting region not stated |
| SUP-AI-04 | Generative AI assistant supplier | AI-04 | Head of IT | 1 | 1 | 1 | 1 | 1 | 1 | 6 | Acceptable | Yearly | Education licence; training on prompts off |
| SUP-AI-05 | Learning platform supplier | AI-06 | Deputy head (academic) | 1 | 0 | 0 | 1 | 1 | 1 | 4 | Acceptable with actions | Each term | Cannot explain AI-writing scores |

## Summary

*Supplier summary*

| Result | Suppliers |
| --- | --- |
| Acceptable | 4 |
| Acceptable with actions | 1 |
| Needs approval | 0 |

| Average score | 5 |
| --- | --- |
