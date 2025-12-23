import os
from flask import Flask, render_template, request
from dotenv import load_dotenv

from db import init_db, SessionLocal, Interaction, CheckLog
from ai import generate_ai_summary

load_dotenv()

app = Flask(__name__)
init_db()

def normalize_list(text: str):
    items = [x.strip().lower() for x in (text or "").split(",")]
    return [x for x in items if x]

def find_interactions(meds: list):
    db = SessionLocal()
    findings = []

    meds_unique = sorted(set(meds))
    for i in range(len(meds_unique)):
        for j in range(i + 1, len(meds_unique)):
            a, b = meds_unique[i], meds_unique[j]
            drug_a, drug_b = sorted([a, b])

            row = db.query(Interaction).filter(
                Interaction.drug_a == drug_a,
                Interaction.drug_b == drug_b
            ).first()

            if row:
                findings.append({
                    "pair": f"{drug_a} + {drug_b}",
                    "severity": row.severity,
                    "note": row.note
                })

    db.close()
    return findings

def summarize_findings(findings):
    if not findings:
        return "No interactions found in local database."
    return "; ".join([f"{f['pair']}({f['severity']})" for f in findings])

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "GET":
        return render_template("index.html", result=None)

    age_text = request.form.get("age", "").strip()
    age = int(age_text) if age_text.isdigit() else 0

    conditions = normalize_list(request.form.get("conditions", ""))
    meds = normalize_list(request.form.get("meds", ""))

    findings = find_interactions(meds)

    # AI summary (only if key exists)
    if not os.getenv("OPENAI_API_KEY"):
        ai_text = "OPENAI_API_KEY missing. Put it in .env (do not upload to GitHub)."
    else:
        ai_text = generate_ai_summary(age, conditions, meds, findings)

    # Log to DB (SQL feature)
    db = SessionLocal()
    log = CheckLog(
        age=age if age > 0 else None,
        conditions=",".join(conditions) if conditions else None,
        meds=",".join(meds),
        findings=summarize_findings(findings),
    )
    db.add(log)
    db.commit()
    db.close()

    return render_template("index.html", result={
        "findings": findings,
        "ai_text": ai_text,
        "age": age,
        "conditions": conditions,
        "meds": meds
    })

if __name__ == "__main__":
    app.run(debug=True)
