CREATE TABLE scripts (
  path TEXT PRIMARY KEY,
  sha256 TEXT NOT NULL,
  language TEXT NOT NULL,
  static_status TEXT NOT NULL,
  static_detail TEXT NOT NULL,
  test_status TEXT NOT NULL,
  test_detail TEXT NOT NULL,
  codeql_clean INTEGER NOT NULL,
  bundle_attested INTEGER NOT NULL,
  disposition TEXT NOT NULL CHECK (disposition IN ('proved', 'needs_proof')),
  commit_sha TEXT NOT NULL,
  updated_at TEXT NOT NULL
);
CREATE INDEX idx_scripts_disposition ON scripts(disposition);
CREATE INDEX idx_scripts_language ON scripts(language);
CREATE INDEX idx_scripts_sha256 ON scripts(sha256);
