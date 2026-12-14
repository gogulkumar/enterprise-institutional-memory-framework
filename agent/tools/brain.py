#!/usr/bin/env python3
"""Look after the brain: check it, search it, and release approved changes.

  brain.py check                     check every note, link and the index
  brain.py index                     rebuild agent/brain/index.md
  brain.py find --task T --date D --comparison C [--subject S]
                                     list the notes a job may use
  brain.py trial RUN_FOLDER OUT      make two clean copies (a and b) for a fair test
  brain.py fingerprint FILE          print the fingerprint of a file
  brain.py release RUN_FOLDER        put an approved change into the live brain
"""
import argparse
import datetime as dt
import hashlib
import os
import re
import shutil
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
KINDS = {"knowledge": "Knowledge", "memory": "Memory",
         "playbooks": "Playbook", "judgment": "Judgment"}
INTRO = {"knowledge": "What things mean", "memory": "What happened, and what is still open",
         "playbooks": "How to do the work", "judgment": "What matters, and when to stop"}
REQUIRED = ["type", "title", "description", "status", "sources", "generated",
            "x-brain-subject", "x-brain-tasks", "x-brain-comparison", "x-brain-revision"]
COMPARISONS = {"any", "latest_only", "forecast_vs_forecast"}
TRIAL_MARK = "THIS_IS_A_TEST_COPY"
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")


class Refused(Exception):
    """The request is not safe or not allowed."""


def split(text):
    """Return (header, body) of a Markdown file. The header is {} if there is none."""
    match = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not match:
        return {}, text
    header = yaml.safe_load(match.group(1))
    if not isinstance(header, dict):
        raise ValueError("the header is not a list of 'name: value' lines")
    return header, match.group(2)


def read(path):
    return split(path.read_text(encoding="utf-8"))


def fingerprint(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def day(value):
    return dt.date.fromisoformat(str(value)[:10])


def notes(root):
    """Every note in the four live folders, with its header."""
    brain = root / "agent/brain"
    for folder in KINDS:
        for path in sorted((brain / folder).glob("*.md")):
            yield folder, path, read(path)[0]


# ---------- index ----------

def build_index(root):
    lines = ["---", 'okf_version: "0.3"', "title: Team brain",
             "description: Approved finance guidance. Use it to review and explain forecasts.",
             "---", "", "<!-- Built by agent/tools/brain.py index. Do not edit by hand. -->"]
    found = list(notes(root))
    for folder in KINDS:
        lines += ["", f"# {INTRO[folder]}", ""]
        for kind, path, header in found:
            if kind == folder and header.get("status") == "stable":
                lines.append(f"* [{header['title']}]({folder}/{path.name}) - {header['description']}")
    return "\n".join(lines) + "\n"


def write_safely(path, text):
    """Write to a side file first, so a crash never leaves half a file."""
    side = path.with_name(path.name + ".tmp")
    side.write_text(text, encoding="utf-8")
    os.replace(side, path)


# ---------- check ----------

def check_note(root, folder, path, header):
    problems = [f"missing '{key}'" for key in REQUIRED if not header.get(key)]
    if header.get("type") != KINDS[folder]:
        problems.append(f"type should be '{KINDS[folder]}'")
    if header.get("status") not in {"draft", "stable", "deprecated"}:
        problems.append("status should be draft, stable or deprecated")
    if header.get("x-brain-comparison") not in COMPARISONS:
        problems.append(f"x-brain-comparison should be one of {sorted(COMPARISONS)}")
    if not isinstance(header.get("x-brain-tasks"), list):
        problems.append("x-brain-tasks should be a list, such as [all]")
    verified = header.get("verified") or {}
    checker = str(verified.get("by", "")) if isinstance(verified, dict) else ""
    on_trial = checker == "process:trial-copy" and (root / TRIAL_MARK).exists()
    if header.get("status") == "stable" and not checker.startswith("human:") and not on_trial:
        problems.append("a live note must be verified by a person ('human:...')")
    for key in ("stale_after", "x-brain-valid-from", "x-brain-valid-to"):
        if header.get(key):
            try:
                day(header[key])
            except ValueError:
                problems.append(f"{key} is not a date like 2026-12-31")
    return problems


def check(root, today):
    """Return (problems, reminders)."""
    problems, reminders = [], []
    for path in sorted(root.rglob("*.md")):
        relative = path.relative_to(root)
        if any(part.startswith(".") for part in relative.parts) or "handoffs" in relative.parts:
            continue
        text = path.read_text(encoding="utf-8")
        try:
            header, _ = split(text)
        except (yaml.YAMLError, ValueError) as error:
            problems.append(f"{relative}: cannot read the header ({error})")
            continue
        if path.name not in {"README.md", "index.md"} and relative.parts[0] in {"agent", "examples"}:
            needed = ("name", "description") if path.name == "SKILL.md" else ("type", "title", "description")
            problems += [f"{relative}: missing '{key}'" for key in needed if not header.get(key)]
        prose = re.sub(r"```.*?```", "", text, flags=re.S)
        for target in LINK.findall(prose):
            if re.match(r"[a-z]+:|#", target):
                continue
            if not (path.parent / target.split("#")[0]).exists():
                problems.append(f"{relative}: broken link to {target}")
    if problems:
        return problems, reminders
    for folder, path, header in notes(root):
        found = check_note(root, folder, path, header)
        problems += [f"{path.relative_to(root)}: {problem}" for problem in found]
        if not found and header.get("stale_after") and day(header["stale_after"]) <= today:
            reminders.append(f"{path.relative_to(root)}: past its review date")
    index = root / "agent/brain/index.md"
    if not problems and (not index.exists() or index.read_text(encoding="utf-8") != build_index(root)):
        problems.append("agent/brain/index.md is out of date. Run: python3 agent/tools/brain.py index")
    return problems, reminders


# ---------- find ----------

def find(root, task, date, comparison, subject=None):
    """Notes that are approved, in date, and allowed for this job."""
    for folder, path, header in notes(root):
        if check_note(root, folder, path, header) or header["status"] != "stable":
            continue
        if not {task, "all"} & set(header["x-brain-tasks"]):
            continue
        if header["x-brain-comparison"] not in {"any", comparison}:
            continue
        if subject and not header["x-brain-subject"].startswith(subject):
            continue
        if header.get("x-brain-valid-from") and date < day(header["x-brain-valid-from"]):
            continue
        if header.get("x-brain-valid-to") and date > day(header["x-brain-valid-to"]):
            continue
        overdue = bool(header.get("stale_after")) and day(header["stale_after"]) <= date
        yield path, header, overdue


# ---------- trial ----------

def make_live(text, checker, now):
    """Turn a draft into a live note, with the name of who checked it."""
    stamp = now.strftime("%Y-%m-%dT%H:%M:%SZ")
    return text.replace("\nstatus: draft\n",
                        f'\nstatus: stable\nverified: {{by: "{checker}", at: "{stamp}"}}\n', 1)


def live_target(root, run):
    """The live note that a run wants to change."""
    decision = yaml.safe_load((run / "decision.yaml").read_text(encoding="utf-8"))
    brain = (root / "agent/brain").resolve()
    live = (root / decision["target"]).resolve()
    if live.parent.parent != brain or live.parent.name not in KINDS or not live.is_file():
        raise Refused("the target must be a live note in one of the four brain folders")
    return decision, live


def trial(root, run, out, now):
    """Copy a = today's brain. Copy b = the same, with the proposed note.

    Only the files a draft needs are copied. Learning runs, the ledger and the
    answer key stay behind, so the agent cannot see the answer.
    """
    if out.exists():
        raise Refused(f"{out} already exists. Choose a new folder")
    if out == root or root in out.parents:
        raise Refused("choose a folder outside this repo, so the agent cannot find the answers")
    decision, _ = live_target(root, run)
    for name in ("a", "b"):
        copy = out / name
        for folder in ("agent/brain", "agent/task-skills", "agent/tools"):
            shutil.copytree(root / folder, copy / folder, ignore=shutil.ignore_patterns("__pycache__", "history"))
        for case in sorted((root / "examples/practice-cases").glob("case-*")):
            shutil.copytree(case, copy / "cases" / case.name)
        (copy / TRIAL_MARK).write_text("A copy for testing. Do not use it for real work.\n", encoding="utf-8")
    swapped = out / "b" / decision["target"]
    swapped.write_text(make_live((run / "proposed.md").read_text(encoding="utf-8"),
                                 "process:trial-copy", now), encoding="utf-8")
    write_safely(out / "b/agent/brain/index.md", build_index(out / "b"))


# ---------- release ----------

def release(root, run, now):
    """Move an approved, tested proposal into the live brain. Refuse anything else."""
    decision, live = live_target(root, run)
    brain = live.parent.parent
    proposal = run / "proposed.md"
    header, _ = read(proposal)
    test, approval = decision["test"], decision["approval"]
    author = header["generated"]["by"]
    if test["result"] != "pass":
        raise Refused(f"the test result is '{test['result']}', not 'pass'")
    if approval["decision"] != "approved":
        raise Refused(f"the owner's decision is '{approval['decision']}', not 'approved'")
    if not str(approval["by"]).startswith("human:"):
        raise Refused("a person must approve the change ('human:...')")
    if not test["by"] or author in {test["by"], approval["by"]}:
        raise Refused("the author cannot test or approve their own change")
    current = fingerprint(proposal)
    if test["proposed_fingerprint"] != current or approval["proposed_fingerprint"] != current:
        raise Refused("the proposed text is not the text that was tested and approved")
    if fingerprint(live) != decision["live_fingerprint_at_start"]:
        raise Refused("the live note changed after this proposal was written. Compare them and test again")
    old_header, _ = read(live)
    old = old_header["x-brain-revision"]
    if header["x-brain-revision"] != old + 1:
        raise Refused(f"the new revision should be {old + 1}")
    if header.get("status") != "draft":
        raise Refused("the proposed note should have the status 'draft'")

    text = make_live(proposal.read_text(encoding="utf-8"), approval["by"], now)
    problems = check_note(root, live.parent.name, live, split(text)[0])
    if problems:
        raise Refused("; ".join(problems))

    history = brain / "history"
    history.mkdir(exist_ok=True)
    kept = live.read_text(encoding="utf-8").replace(
        "\nstatus: stable\n",
        f"\nstatus: deprecated\nsuperseded_by: /{live.parent.name}/{live.name}\n", 1)
    # Old notes sit one folder down from the brain, like live notes, so their links
    # to other folders still work. Links inside the same folder need the folder name.
    kept = re.sub(r"\]\((?!\.\./|[a-z]+:|#|/)", f"](../{live.parent.name}/", kept)
    write_safely(history / f"{live.stem}.r{old}.md", kept)
    write_safely(live, text)
    write_safely(brain / "index.md", build_index(root))
    return live


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path, default=ROOT, help=argparse.SUPPRESS)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("check")
    commands.add_parser("index")
    search = commands.add_parser("find")
    search.add_argument("--task", required=True)
    search.add_argument("--date", required=True, type=dt.date.fromisoformat, help="the date of the review")
    search.add_argument("--comparison", required=True, choices=sorted(COMPARISONS - {"any"}))
    search.add_argument("--subject")
    copies = commands.add_parser("trial")
    copies.add_argument("run", type=Path)
    copies.add_argument("out", type=Path)
    commands.add_parser("fingerprint").add_argument("file", type=Path)
    commands.add_parser("release").add_argument("run", type=Path)
    args = parser.parse_args(argv)
    root = args.root.resolve()

    if args.command == "check":
        problems, reminders = check(root, dt.date.today())
        for line in reminders:
            print("REVIEW ", line)
        for line in problems:
            print("PROBLEM", line)
        print("All good." if not problems else f"{len(problems)} problem(s) found.")
        return 1 if problems else 0
    if args.command == "index":
        write_safely(root / "agent/brain/index.md", build_index(root))
        print("Index rebuilt.")
    elif args.command == "find":
        count = 0
        for path, header, overdue in find(root, args.task, args.date, args.comparison, args.subject):
            count += 1
            warning = "  [past its review date: check before use]" if overdue else ""
            print(f"{path.relative_to(root)}  (revision {header['x-brain-revision']}){warning}\n    {header['description']}")
        if not count:
            print("No approved note fits. Work from the sources and say what is unknown.")
    elif args.command == "fingerprint":
        print(fingerprint(args.file))
    else:
        now = dt.datetime.now(dt.timezone.utc)
        try:
            if args.command == "trial":
                trial(root, args.run.resolve(), args.out.resolve(), now)
                print(f"Made {args.out}/a (today's brain) and {args.out}/b (with the proposed note).")
            else:
                live = release(root, args.run.resolve(), now)
                print(f"Released: {live.relative_to(root)}")
        except Refused as reason:
            print(f"Refused: {reason}.")
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
