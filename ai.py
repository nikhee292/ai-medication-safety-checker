import os
from dotenv import load_dotenv
load_dotenv()
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

SAFETY_INSTRUCTIONS = """
You are a medication safety information assistant for a demo portfolio app.
Rules:
- Do NOT provide medical advice, prescriptions, dosing, or instructions to start/stop medications.
- Use cautious language and recommend consulting a licensed clinician/pharmacist.
- Provide general informational warnings only.
- Keep output simple and structured.
"""

def build_prompt(age, conditions_list, meds_list, findings):
    conditions_text = ", ".join(conditions_list) if conditions_list else "None provided"
    meds_text = ", ".join(meds_list)

    findings_text = "None found in local database."
    if findings:
        lines = []
        for f in findings:
            lines.append(f"- Pair: {f['pair']} | Severity: {f['severity']} | Note: {f['note']}")
        findings_text = "\n".join(lines)

    return f"""
User profile:
- Age: {age}
- Conditions: {conditions_text}
- Medications/Substances: {meds_text}

Local database interaction findings:
{findings_text}

Task:
1) Give an overall risk label (Low/Medium/High) based only on the findings shown.
2) Explain each finding in 1–2 lines (plain English).
3) Give safe next steps (non-medical), like asking a pharmacist, confirming with doctor, not self-adjusting meds.

Output format EXACTLY:
Overall Risk: <Low/Medium/High/Unknown>
Findings:
- ...
Next Steps:
- ...
Disclaimer: <one line>
"""

def generate_ai_summary(age, conditions_list, meds_list, findings):
    if not findings:
        return (
            "Overall Risk: Unknown\n"
            "Findings:\n"
            "- No known interactions found in the local database.\n"
            "Next Steps:\n"
            "- Keep a list of medications and share with your pharmacist or doctor.\n"
            "Disclaimer: This is an educational demo, not medical advice."
        )

    highest = "Low"
    for f in findings:
        if f["severity"] == "High":
            highest = "High"
            break
        elif f["severity"] == "Medium":
            highest = "Medium"

    lines = []
    for f in findings:
        lines.append(f"- {f['pair']} ({f['severity']}): {f['note']}")

    return (
        f"Overall Risk: {highest}\n"
        "Findings:\n"
        + "\n".join(lines)
        + "\nNext Steps:\n"
        "- Do not change medications on your own.\n"
        "- Confirm safety with a licensed pharmacist or clinician.\n"
        "- Bring this interaction list to your appointment.\n"
        "Disclaimer: This is an educational demo, not medical advice."
    )

