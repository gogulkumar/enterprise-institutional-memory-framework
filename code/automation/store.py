"""The saved list of work. Used by watcher.py and triage.py."""
import contextlib
import datetime as dt
import sqlite3
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent

TABLES = """
CREATE TABLE IF NOT EXISTS checkpoints (
    source TEXT PRIMARY KEY, version INTEGER NOT NULL, fingerprint TEXT NOT NULL,
    body BLOB NOT NULL, last_error TEXT);
CREATE TABLE IF NOT EXISTS jobs (
    id INTEGER PRIMARY KEY, event TEXT NOT NULL UNIQUE, skill TEXT NOT NULL,
    priority TEXT NOT NULL, due TEXT, needs_file TEXT, what_happened TEXT NOT NULL,
    before BLOB, after BLOB,
    status TEXT NOT NULL DEFAULT 'ready', held_until TEXT,
    question TEXT, message TEXT);
CREATE TABLE IF NOT EXISTS questions (
    id TEXT PRIMARY KEY, job INTEGER NOT NULL, asked_at TEXT NOT NULL);
"""


def settings(name, folder=HERE):
    return yaml.safe_load((folder / name).read_text(encoding="utf-8"))


def jobs():
    """What each job is, by its id."""
    return {job["id"]: job for job in settings("responsibilities.yaml", ROOT / "settings")["responsibilities"]}


def now():
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0)


@contextlib.contextmanager
def saved(path=HERE / "work_queue.db"):
    """Open the list. Everything inside the block is saved together, or not at all."""
    db = sqlite3.connect(path, timeout=10, isolation_level=None)
    db.row_factory = sqlite3.Row
    try:
        db.executescript(TABLES)
        db.execute("BEGIN IMMEDIATE")
        yield db
        db.execute("COMMIT")
    except BaseException:
        if db.in_transaction:
            db.execute("ROLLBACK")
        raise
    finally:
        db.close()
