import sqlite3
import os

class DB:
    def __init__(self, path):
        # path is file path like 'agent_demo.db'
        self.path = path
        # ensure DB exists
        if not os.path.exists(self.path):
            self._initialize()

    def _conn(self):
        return sqlite3.connect(self.path)

    def _initialize(self):
        c = self._conn()
        c.executescript("""
        CREATE TABLE IF NOT EXISTS emails (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          from_email TEXT,
          to_email TEXT,
          subject TEXT,
          body TEXT,
          received_at TEXT,
          processed INTEGER DEFAULT 0,
          intent TEXT,
          created_at TEXT DEFAULT (datetime('now'))
        );
        CREATE TABLE IF NOT EXISTS extracted_entities (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          email_id INTEGER,
          entity_type TEXT,
          entity_text TEXT,
          confidence REAL
        );
        CREATE TABLE IF NOT EXISTS tasks (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          email_id INTEGER,
          assigned_to TEXT,
          status TEXT DEFAULT 'open'
        );
        """)
        c.commit()
        c.close()

    def update_email_intent(self, email_id, intent):
        c = self._conn(); cur = c.cursor()
        cur.execute('UPDATE emails SET intent=? WHERE id=?', (intent, email_id))
        c.commit(); c.close()

    def insert_entity(self, email_id, e_type, text, confidence):
        c = self._conn(); cur = c.cursor()
        cur.execute('INSERT INTO extracted_entities (email_id, entity_type, entity_text, confidence) VALUES (?, ?, ?, ?)', (email_id, e_type, text, confidence))
        c.commit(); c.close()

    def insert_task(self, email_id, assigned_to):
        c = self._conn(); cur = c.cursor()
        cur.execute('INSERT INTO tasks (email_id, assigned_to) VALUES (?, ?)', (email_id, assigned_to))
        c.commit(); c.close()

    def mark_processed(self, email_id):
        c = self._conn(); cur = c.cursor()
        cur.execute('UPDATE emails SET processed=1 WHERE id=?', (email_id,))
        c.commit(); c.close()

    def get_daily_summary(self):
        c = self._conn(); cur = c.cursor()
        cur.execute('SELECT intent, count(*) FROM emails WHERE date(created_at)=date("now") GROUP BY intent')
        rows = cur.fetchall(); c.close()
        return {r[0] or 'unknown': r[1] for r in rows}
