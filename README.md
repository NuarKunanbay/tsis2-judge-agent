## TSIS 2 – Judge Agent (AI Evals)

This folder contains the deliverables for **TSIS 2: The "Judge Agent" (AI Evals)**, built on top of the TSIS 1 project **AI Procurement Compliance Agent for Halyk Bank**.

- **Path chosen**: Path B – Python SDK / Engineering
- **Scenario**: Check whether junior developer code matches a procurement-related PRD derived from TSIS 1.

### Files

- `prd.txt` – The Product Requirement description that defines the expected behavior.
- `code_submission.py` – A junior developer’s implementation that **intentionally fails** one requirement.
- `system_prompt.txt` – System instructions for the Judge Agent (Senior Architect / QA Judge persona).
- `judge.py` – Python script that calls Gemini with the PRD and code submission, and writes `compliance_report.json`.
- `compliance_report.json` – Example / placeholder JSON output in the required schema.

