from db import SessionLocal, init_db, Interaction

STARTER_INTERACTIONS = [
    # Common, well-known examples (demo only)
    ("ibuprofen", "warfarin", "High", "May increase bleeding risk."),
    ("aspirin", "warfarin", "High", "May increase bleeding risk."),
    ("sertraline", "tramadol", "High", "May increase risk of serotonin syndrome."),
    ("lisinopril", "potassium", "Medium", "May raise potassium levels (hyperkalemia risk)."),
    ("metformin", "alcohol", "Medium", "May increase risk of adverse effects; discuss with a clinician."),
    ("clopidogrel", "omeprazole", "Medium", "May reduce clopidogrel effectiveness in some patients."),
]

def norm(x: str) -> str:
    return x.strip().lower()

def main():
    init_db()
    db = SessionLocal()

    for a, b, sev, note in STARTER_INTERACTIONS:
        a, b = norm(a), norm(b)
        drug_a, drug_b = sorted([a, b])

        exists = db.query(Interaction).filter(
            Interaction.drug_a == drug_a,
            Interaction.drug_b == drug_b
        ).first()

        if not exists:
            db.add(Interaction(drug_a=drug_a, drug_b=drug_b, severity=sev, note=note))

    db.commit()
    db.close()
    print("Seed completed: starter interactions inserted.")

if __name__ == "__main__":
    main()
