\# AI Medication Safety \& Interaction Checker



A healthcare demo application that detects potential drug interactions using a SQL database and generates safety explanations using AI-style prompt reasoning (with fallback mode).



> Disclaimer: Educational demo only. Not medical advice. Consult a licensed clinician/pharmacist.



\## Features

\- Drug interaction detection from local SQL database

\- AI-style safety summary with graceful fallback (works even without API credits)

\- Flask web UI

\- Interaction history logging



\## Tech Stack

Python, Flask, SQLite, SQLAlchemy, HTML/CSS



\## Run Locally

```bash

python -m venv venv

venv\\Scripts\\activate

pip install -r requirements.txt

python seed.py

python app.py

----------------------

Example



Input: ibuprofen, warfarin

Output: High-risk interaction warning + explanation





---



\## Step 4 — Generate `requirements.txt`

In Command Prompt (inside your project folder), run:

```bash

pip freeze > requirements.txt



