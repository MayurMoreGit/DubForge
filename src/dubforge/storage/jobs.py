from contextlib import contextmanager
from pathlib import Path
import sqlite3
import uuid
from datetime import datetime, timezone

class JobStore:
    """Optional local job metadata. Never stores media or transcripts."""
    def __init__(self, path: Path):
        self.path = path
        with self.connect() as db:
            db.execute("""CREATE TABLE IF NOT EXISTS jobs (
              id TEXT PRIMARY KEY, created_at TEXT NOT NULL, updated_at TEXT NOT NULL,
              source_lang TEXT NOT NULL, target_lang TEXT NOT NULL,
              status TEXT NOT NULL CHECK(status IN ('running','succeeded','failed')),
              stage TEXT NOT NULL)""")

    @contextmanager
    def connect(self):
        db = sqlite3.connect(self.path, timeout=10)
        db.row_factory = sqlite3.Row
        try:
            with db:
                yield db
        finally:
            db.close()

    @staticmethod
    def now():
        return datetime.now(timezone.utc).isoformat()

    def start(self, source: str, target: str) -> str:
        job = uuid.uuid4().hex
        now = self.now()
        with self.connect() as db:
            db.execute("INSERT INTO jobs VALUES (?,?,?,?,?,?,?)", (job, now, now, source, target, "running", "validate"))
        return job

    def update(self, job: str, stage: str, status: str = "running"):
        with self.connect() as db:
            db.execute("UPDATE jobs SET updated_at=?, stage=?, status=? WHERE id=?", (self.now(), stage, status, job))

    def recent(self, limit: int = 20) -> list[dict]:
        if not 1 <= limit <= 1000:
            raise ValueError("limit must be 1..1000")
        with self.connect() as db:
            return [dict(row) for row in db.execute("SELECT * FROM jobs ORDER BY created_at DESC LIMIT ?", (limit,))]
