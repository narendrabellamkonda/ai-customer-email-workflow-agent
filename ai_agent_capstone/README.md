# AI Customer Workflow & Email Automation Agent

Demo project for Kaggle × Google Agents Intensive Capstone (Enterprise Track).

## What's included
- `code/` — core agent code and tools
- `infra/db_schema.sql` — DB schema
- `notebooks/` — demo & evaluation notebooks (optional)

## Quickstart (local demo)
1. Ensure you have Python 3.8+ installed.
2. (Optional) create venv: `python -m venv venv && source venv/bin/activate`
3. Initialize demo DB and seed sample email:
   ```python
   python - <<'PY'
   import sqlite3
   conn = sqlite3.connect('agent_demo.db')
   with open('infra/db_schema.sql') as f:
       conn.executescript(f.read())
   cur = conn.cursor()
   cur.execute("INSERT INTO emails (from_email,to_email,subject,body,received_at) VALUES (?,?,?,?,datetime('now'))",
               ('customer@example.com','support@company.com','Invoice submission','Hello, please process invoice INV-12345',))
   conn.commit(); conn.close()
   PY
   ```
4. Run the coordinator (demo mode):
   ```bash
   python code/agent_core.py
   ```
5. Inspect the DB (emails, extracted_entities, tasks) using sqlite3 or the included demo notebook.

## Notes
- This is a demo skeleton. Replace placeholder LLM functions in `code/tools/nlp_tools.py` with real API calls.
- Do NOT commit API keys to the repository.
