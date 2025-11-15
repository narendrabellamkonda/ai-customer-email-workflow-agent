import sqlite3

DB = 'agent_demo.db'

def fetch_unprocessed_emails(batch_size=10):
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute('SELECT id, from_email, to_email, subject, body, received_at FROM emails WHERE processed=0 LIMIT ?', (batch_size,))
    rows = cur.fetchall()
    conn.close()
    emails = []
    for r in rows:
        emails.append({'id': r[0], 'from_email': r[1], 'to_email': r[2], 'subject': r[3], 'body': r[4], 'received_at': r[5]})
    return emails
