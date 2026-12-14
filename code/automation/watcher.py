#!/usr/bin/env python3
"""Look for changed files and near deadlines, and save a job for each. Uses no AI."""
import datetime as dt
import hashlib
import sys

import store


def add_job(db, event, skill, priority, text, due=None, needs_file=None, before=None, after=None):
    """Save one job. The same event is never saved twice."""
    return db.execute(
        "INSERT OR IGNORE INTO jobs (event, skill, priority, due, needs_file, what_happened, before, after) "
        "VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        (event, skill, priority, due, needs_file, text, before, after)).rowcount


def look_at_source(db, root, source):
    """Return (new jobs, error). Keeps the old version when a file cannot be read."""
    seen = db.execute("SELECT * FROM checkpoints WHERE source = ?", (source["id"],)).fetchone()
    try:
        body = (root / source["path"]).read_bytes()
    except OSError as error:
        reason = f"{source['id']}: cannot read {source['path']} ({error.strerror})"
        db.execute("UPDATE checkpoints SET last_error = ? WHERE source = ?", (reason, source["id"]))
        return 0, reason
    mark = hashlib.sha256(body).hexdigest()
    if seen is None:
        db.execute("INSERT INTO checkpoints VALUES (?, 1, ?, ?, NULL)", (source["id"], mark, body))
        return 0, None
    if seen["fingerprint"] == mark:
        db.execute("UPDATE checkpoints SET last_error = NULL WHERE source = ?", (source["id"],))
        return 0, None
    if seen["body"].split() == body.split():  # only spaces or blank lines moved
        db.execute("UPDATE checkpoints SET fingerprint = ?, body = ?, last_error = NULL WHERE source = ?",
                   (mark, body, source["id"]))
        return 0, None
    version = seen["version"] + 1
    added = add_job(db, f"{source['id']}:{version}", source["job"], source["priority"],
                    f"{source['path']} changed.", before=seen["body"], after=body)
    db.execute("UPDATE checkpoints SET version = ?, fingerprint = ?, body = ?, last_error = NULL "
               "WHERE source = ?", (version, mark, body, source["id"]))
    return added, None


def watch_once(root=store.ROOT, folder=store.HERE, today=None):
    """One look at everything. Returns (new jobs, errors)."""
    if not store.settings("guardrails.yaml", folder)["switches"]["watching"]:
        raise PermissionError("Watching is off. The owner can turn it on in guardrails.yaml.")
    today = today or dt.date.today()
    added, errors = 0, []
    for source in store.settings("sources.yaml", folder)["sources"] or []:
        # The file version and the job are saved together.
        with store.saved(folder / "work_queue.db") as db:
            new, error = look_at_source(db, root, source)
        added += new
        errors += [error] if error else []
    with store.saved(folder / "work_queue.db") as db:
        for item in store.settings("calendar_sla.yaml", folder)["deadlines"] or []:
            due = dt.date.fromisoformat(item["due"])
            if due - dt.timedelta(days=item["start_days_before"]) <= today <= due:
                added += add_job(db, f"deadline:{item['id']}", item["task_skill"], item["priority"],
                                 f"{item['id']} is due on {due}.", due=item["due"],
                                 needs_file=item.get("ready_when_file_exists"))
    return added, errors


if __name__ == "__main__":
    try:
        jobs, problems = watch_once()
    except PermissionError as reason:
        sys.exit(str(reason))
    for problem in problems:
        print("ERROR", problem)
    print(f"{jobs} new job(s)." if jobs or not problems else "The check is not complete.")
    sys.exit(1 if problems else 0)
