"""
TSIS 2 – Judge Agent (Path B: Python SDK)

This script reads:
- system_prompt.txt   (Judge instructions)
- prd.txt             (Product Requirements Document)
- code_submission.py  (Junior dev attempt)

It then sends them to a Gemini model and writes the JSON response to:
- compliance_report.json

Prerequisites:
    pip install -q -U google-generativeai
    export GOOGLE_API_KEY="your_key_here"
"""

import json
import os
from pathlib import Path

import google.generativeai as genai


ROOT = Path(__file__).resolve().parent


def load_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def build_prompt(prd_text: str, code_text: str) -> str:
    return (
        "PRD:\n"
        "-----\n"
        f"{prd_text}\n\n"
        "CODE SUBMISSION (Python):\n"
        "-------------------------\n"
        f"{code_text}\n"
    )


def main() -> None:
    api_key = os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        raise RuntimeError("GOOGLE_API_KEY environment variable is not set.")

    genai.configure(api_key=api_key)

    system_prompt = load_text(ROOT / "system_prompt.txt")
    prd_text = load_text(ROOT / "prd.txt")
    code_text = load_text(ROOT / "code_submission.py")

    model = genai.GenerativeModel(
        model_name="gemini-1.5-flash",
        system_instruction=system_prompt,
    )

    prompt = build_prompt(prd_text, code_text)
    response = model.generate_content(prompt)

    raw_text = response.text.strip()

    # Best-effort parse + validation of the JSON
    try:
        report = json.loads(raw_text)
    except json.JSONDecodeError as e:
        # If the model did not follow instructions, still persist the raw output for debugging.
        (ROOT / "compliance_report.json").write_text(
            json.dumps(
                {
                    "error": "Model did not return valid JSON",
                    "raw_output": raw_text,
                    "details": str(e),
                },
                indent=2,
            ),
            encoding="utf-8",
        )
        return

    # Optionally, you could enforce the exact schema here.
    (ROOT / "compliance_report.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()

