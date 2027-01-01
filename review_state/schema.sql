PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS records (
  id TEXT PRIMARY KEY,
  kind TEXT NOT NULL,
  subject TEXT NOT NOT NULL,
  status TEXT NOT NULL,
  branch TEXT,
  commit_sha TEXT,
  script_path TEXT,
  run_id TEXT,
  run_conclusion TEXT,
  attested INTEGER NOT NULL DEFAULT 0,
  evidence TEXT,
  updated_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS classifications (
  record_id TEXT PRIMARY KEY,
  category TEXT NOT NULL,
  reason TEXT NOT NULL,
  FOREIGN KEY(record_id) REFERENCES records(id)
);

CREATE INDEX IF NOT EXISTS idx_records_status ON records(status);
CREATE INDEX IF NOT EXISTS idx_records_commit ON records(commit_sha);
CREATE INDEX IF NOT EXISTS idx_records_attested ON records(attested);
