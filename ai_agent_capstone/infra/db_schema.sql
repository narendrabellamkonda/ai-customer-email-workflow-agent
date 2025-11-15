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
