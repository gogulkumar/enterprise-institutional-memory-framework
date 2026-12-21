#!/usr/bin/env python3
"""Look after a company's brain: check it, search it, and release approved changes.

Each team has a folder in brain/. If there is only one, the tool finds it. If there are more,
add --team NAME before the command. "check" always looks at all of them.

  brain.py start NAME                set up a new team: empty folders and pages to fill in
  brain.py learn "TITLE"             open a new learning run, with all its pages
  brain.py check                     check every note, link and learning run
  brain.py index                     rebuild the list and the map of the brain
  brain.py new KIND                  print an empty note with the right sections
  brain.py find [--subject S] [--task T] [--date D] [--comparison C]
                                     list the notes a job may use
  brain.py trial RUN_FOLDER OUT      make two clean copies (a and b) for a fair test
  brain.py fingerprint PATH          print the fingerprint of a file, or of the learning skill
  brain.py release RUN_FOLDER        put an approved change into the live brain
  brain.py approve NOTE --by human:NAME
                                     a person has checked a draft note: make it live
  brain.py undo NOTE --by human:NAME go back to the version before
  brain.py dispute NOTE --by NAME --why TEXT
                                     hide a note while people disagree about it
  brain.py settle NOTE --by human:NAME
                                     people agree again: show the note
"""
import argparse
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import sys
from pathlib import Path

if sys.version_info < (3, 10):
    sys.exit("This needs Python 3.10 or newer. You have " + sys.version.split()[0] + ".")
try:
    import yaml
except ImportError:
    sys.exit("One package is missing. Run: python3 -m pip install -r requirements.txt")

ROOT = Path(__file__).resolve().parents[2]
SAMPLE = "sample-company"
KINDS = {"knowledge": "Knowledge", "memory": "Memory",
         "playbooks": "Playbook", "judgment": "Judgment"}
INTRO = {"knowledge": "What things mean", "memory": "What happened, and what is still open",
         "playbooks": "How to do the work", "judgment": "What matters, and when to stop"}
REQUIRED = ["type", "title", "description", "status", "sources", "generated", "stale_after", "x-brain"]
DETAILS = ["kind", "subject", "also_called", "version", "owner", "scope", "comparison", "connected_to"]
STATES = {"open", "met", "missed", "closed"}
ENDED = STATES - {"open"}
LEVELS = {"company", "team", "job"}
SLUG = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
RUN_FILES = ["run.md", "sources.md", "questions.md", "before.md", "evidence.md", "coverage.md",
             "proposed.md", "test-plan.md", "after.md", "decision.md"]
# The check looks only here, so other folders in the repo can have their own rules.
PRIVATE = ["brain", "examples"]  # git ignores these, so public pages must not link to them
TEMPLATES = "skill/templates"
NAMES = "private-names.txt"  # git ignores this list, because it holds the names we must not publish
CHECKED = ["guides", "skill", "examples", "brain", "report-agents", "code"]
SKILL_FILES = ["SKILL.md", "prompts/*.md", "references/*.md", "lifecycle/*.md", "templates/assignment/*"]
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
    """A code that changes if one letter changes. For the skill folder, it covers the instructions."""
    if path.is_file():
        # The same text gives the same code on every computer, whatever the line endings are.
        return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
    total = hashlib.sha256()
    for pattern in SKILL_FILES:
        for file in sorted(path.glob(pattern)):
            total.update(f"{file.relative_to(path).as_posix()}:{fingerprint(file)}\n".encode())
    return total.hexdigest()


def settings(path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def day(value):
    return dt.date.fromisoformat(str(value)[:10])


def ontology(root):
    """The rules at the end of skill/references/types-of-learning.md."""
    text = (root / "skill/references/types-of-learning.md").read_text(encoding="utf-8")
    return yaml.safe_load(re.findall(r"```yaml\n(.*?)```", text, re.S)[-1])


def sections(body):
    """Each '# Heading' with the text under it. Code blocks are not headings."""
    found, name, in_code = {}, None, False
    for line in body.splitlines():
        in_code ^= line.startswith("```")
        heading = None if in_code else re.match(r"##? (.+)", line)
        if heading:
            name = heading.group(1).strip()
            found[name] = ""
        elif name:
            found[name] += line + "\n"
    return found


def home(root, company):
    return root / "brain" / company / "notes"


def companies(root):
    return sorted(path.parent.name for path in (root / "brain").glob("*/notes"))


def notes(root, company=SAMPLE):
    """Every note in the four live folders, with its header."""
    brain = home(root, company)
    for folder in KINDS:
        for path in sorted((brain / folder).glob("*.md")):
            yield folder, path, read(path)[0]


# ---------- approvals ----------
# Every live note has its fingerprint saved here when a person approves it. If someone
# changes the note by hand, the fingerprints differ, and the search stops using the note.

def approvals(root, company=SAMPLE):
    path = home(root, company) / "approvals.md"
    header = read(path)[0] if path.is_file() else {}
    return {"approvals": header.get("approvals") or [], "disputes": header.get("disputes") or []}


def save_approvals(root, company, log):
    def rows(items):
        return "".join("  - " + json.dumps(item, ensure_ascii=False) + "\n" for item in items) or "  []\n"
    text = ("---\ntype: Approvals\ntitle: Who approved what\n"
            "description: Each approved note, who approved it, and the fingerprint of the exact text.\n"
            f"approvals:\n{rows(log['approvals'])}disputes:\n{rows(log['disputes'])}---\n\n"
            "# Who approved what\n\n<!-- Built by code/tools/brain.py. Do not edit by hand. -->\n\n"
            "If someone changes an approved note by hand, its fingerprint no longer matches. "
            "The check reports it, and the search stops using the note.\n\n"
            "| Note | Version | State | Approved by | When | Came from |\n|---|---|---|---|---|---|\n")
    text += "".join(f"| {a['note']} | {a['version']} | {a['state']} | {a['by']} | {a['at'][:10]} | {a['from']} |\n"
                    for a in log["approvals"])
    if log["disputes"]:
        text += "\n## Notes people disagree about\n\nThe search hides these.\n\n| Note | Why | Raised by | When |\n|---|---|---|---|\n"
        text += "".join(f"| {d['note']} | {d['why']} | {d['by']} | {d['at'][:10]} |\n" for d in log["disputes"])
    write_safely(home(root, company) / "approvals.md", text)


def in_use(log, name):
    return next((a for a in log["approvals"] if a["note"] == name and a["state"] == "in use"), None)


def record(root, company, live, by, now, source):
    """Save the approval of the text that is live now."""
    log, name = approvals(root, company), f"{live.parent.name}/{live.name}"
    for old in log["approvals"]:
        if old["note"] == name and old["state"] == "in use":
            old["state"] = "replaced"
    log["approvals"].append({"note": name, "version": read(live)[0]["x-brain"]["version"], "state": "in use",
                             "by": by, "at": now.strftime("%Y-%m-%dT%H:%M:%SZ"), "from": source,
                             "fingerprint": fingerprint(live)})
    save_approvals(root, company, log)


def held_back(root, company=SAMPLE):
    """Live notes the search must not use, and why."""
    log, held = approvals(root, company), {}
    disputed = {d["note"]: d["why"] for d in log["disputes"]}
    for folder, path, header in notes(root, company):
        if header.get("status") != "stable":
            continue
        name = f"{folder}/{path.name}"
        approved = in_use(log, name)
        on_trial = (root / TRIAL_MARK).exists() and (header.get("verified") or {}).get("by") == "process:trial-copy"
        if name in disputed:
            held[name] = f"people disagree about it: {disputed[name]}"
        elif on_trial:
            continue
        elif not approved:
            held[name] = "nobody has approved it"
        elif approved["fingerprint"] != fingerprint(path):
            held[name] = "it was changed after it was approved"
    return held


# ---------- index ----------

def build_index(root, company=SAMPLE):
    lines = ["---", 'okf_version: "0.3"', f"title: The {company} brain",
             "description: What the team knows. Notes marked as drafts still need a person to check them.",
             "---", "", "<!-- Built by code/tools/brain.py index. Do not edit by hand. -->"]
    found = list(notes(root, company))
    lines += ["", "See also [the map](graph.md) of how these notes connect, and [who approved what](approvals.md)."]
    for folder in KINDS:
        lines += ["", f"# {INTRO[folder]}", ""]
        for kind, path, header in found:
            if kind == folder and header.get("status") != "deprecated":
                draft = " (draft)" if header["status"] == "draft" else ""
                lines.append(f"* [{header['title']}]({folder}/{path.name}){draft} - {header['description']}")
    return "\n".join(lines) + "\n"


def live_links(root, company=SAMPLE):
    """Every link between the notes in use or waiting for a check: (from, link, to)."""
    live = {f"/{folder}/{path.name}": header for folder, path, header in notes(root, company)
            if header.get("status") != "deprecated"}
    return live, [(name, link, link["note"]) for name, header in live.items()
                  for link in header["x-brain"]["connected_to"] if link["note"] in live]


def build_graph(root, company=SAMPLE):
    live, links = live_links(root, company)
    number = {name: f"n{i}" for i, name in enumerate(live)}
    lines = ["# The map", "", "<!-- Built by code/tools/brain.py index. Do not edit by hand. -->", "",
             "How the notes connect. Read an arrow as a sentence: \"this note **uses** that note\".",
             "The words on the arrows are explained in [the types of learning](../../../skill/references/types-of-learning.md).", "",
             "```mermaid", "flowchart LR"]
    for folder in KINDS:
        lines.append(f"    subgraph {folder}")
        lines += [f'        {number[name]}["{header["title"]}<br/><i>{header["x-brain"]["kind"]}</i>"]'
                  for name, header in live.items() if name.startswith(f"/{folder}/")]
        lines.append("    end")
    lines += [f"    {number[a]} -->|{link['how'].replace('_', ' ')}| {number[b]}" for a, link, b in links]
    lines += ["```", "", "## If this changes, look again at these", "",
              "| If this changes | Look again at | Because |", "|---|---|---|"]

    def title(name):
        return f"[{live[name]['title']}]({name[1:]})"
    for name in live:
        lines += [f"| {title(name)} | {title(a)} | {link['why']} |" for a, link, b in links if b == name]
    lines += ["", "## Who each note helps", "", "| Note | Kind | Helps | Checked by a person | Check again on |", "|---|---|---|---|---|"]
    for name, header in live.items():
        scope = header["x-brain"]["scope"]
        who = {"company": "The whole company", "team": "The finance team"}.get(scope["level"], ", ".join(scope["jobs"]))
        state = "Yes" if header["status"] == "stable" else "**Not yet**"
        lines.append(f"| {title(name)} | {header['x-brain']['kind']} | {who} | {state} | {header['stale_after']} |")
    alone = [name for name in live if not any(name in (a, b) for a, _, b in links)]
    if alone:
        lines += ["", "**Not connected to anything yet:** " + ", ".join(title(name) for name in alone) +
                  ". Ask if each one is useful, or what it belongs with."]
    return "\n".join(lines) + "\n"


def rebuild(root, company=SAMPLE):
    write_safely(home(root, company) / "index.md", build_index(root, company))
    write_safely(home(root, company) / "graph.md", build_graph(root, company))


def write_safely(path, text):
    """Write to a side file first, so a crash never leaves half a file."""
    side = path.with_name(path.name + ".tmp")
    side.write_text(text, encoding="utf-8", newline="\n")
    os.replace(side, path)


# ---------- check ----------

def check_note(root, folder, text, rules=None, company=SAMPLE):
    """Everything a tool can check in one note. It cannot see if the text is good."""
    header, body = split(text)
    rules = rules or ontology(root)
    problems = [f"missing '{key}'" for key in REQUIRED if not header.get(key)]
    details = header.get("x-brain") or {}
    problems += [f"missing 'x-brain: {key}'" for key in DETAILS if key not in details]
    if problems:
        return problems
    role = details.get("playbook_role")
    if role is not None and (details["kind"] != "steps" or role not in {"investigation", "execution", "mixed"}):
        problems.append("playbook_role is investigation, execution or mixed, on steps notes only")
    kind = rules["kinds"].get(details["kind"])
    if not kind:
        return [f"'{details['kind']}' is not one of the kinds in types-of-learning.md"]
    if kind["folder"] != folder or kind["type"] != header["type"]:
        problems.append(f"a '{details['kind']}' note needs the type {kind['type']} and the folder {kind['folder']}")
    if header["status"] not in {"draft", "stable", "deprecated"}:
        problems.append("status should be draft, stable or deprecated")
    if not str(details["comparison"] or "").strip():
        problems.append("comparison should be 'any', or the one comparison this note is for")
    scope = details["scope"]
    if scope.get("level") not in LEVELS or not isinstance(scope.get("jobs"), list) or not scope["jobs"]:
        problems.append("scope needs a level (company, team or job) and a list of jobs")
    elif (scope["level"] == "job") == ("all" in scope["jobs"]):
        problems.append("scope: name the jobs for the level 'job', and use [all] for team and company")

    # Who added it, who checked it, and what it is based on
    if not (header["generated"] or {}).get("by") or not header["generated"].get("at"):
        problems.append("generated needs 'by' and 'at': who added it, and when")
    verified = header.get("verified") or {}
    checker = str(verified.get("by", "")) if isinstance(verified, dict) else ""
    on_trial = checker == "process:trial-copy" and (root / TRIAL_MARK).exists()
    if header["status"] == "stable" and not checker.startswith("human:") and not on_trial:
        problems.append("a live note must be verified by a person ('human:...')")
    for source in header["sources"]:
        if not source.get("version"):
            problems.append(f"the source '{source.get('id')}' has no version")
        if not re.match(r"https?://|/|no link: .", str(source.get("resource", ""))):
            problems.append(f"the source '{source.get('id')}' needs a link, or 'no link: the reason'")

    # Dates
    valid, learned = details.get("valid") or {}, details.get("learned_period") or {}
    dates = {"stale_after": header["stale_after"], "expected_by": details.get("expected_by"),
             **{f"valid {k}": v for k, v in valid.items()}, **{f"learned_period {k}": v for k, v in learned.items()}}
    for name, value in dates.items():
        try:
            day(value or "2000-01-01")
        except ValueError:
            problems.append(f"{name} is not a date like 2026-12-31")

    # What each kind needs
    found = sections(body)
    problems += [f"the section '{name}' is missing or empty" for name in rules["every_note"] + kind["sections"]
                 if not found.get(name, "").strip()]
    links = details["connected_to"]
    ways = [link.get("how") for link in links]
    if folder == "memory" and not (valid.get("from") and valid.get("to")):
        problems.append("a memory note needs 'valid' with a first and last day")
    if details["kind"] in {"expectation", "watch"} and details.get("state") not in STATES:
        problems.append(f"it needs a state: {', '.join(sorted(STATES))}")
    if details["kind"] == "expectation" and not details.get("expected_by"):
        problems.append("an expectation needs 'expected_by'")
    if details["kind"] in {"expectation", "watch"} and "watches" not in ways:
        problems.append("it needs a 'watches' link to the thing it waits for")
    if details["kind"] == "join" and ways.count("joins") < 2:
        problems.append("a join needs a 'joins' link to both tables")
    if details["kind"] == "choice" and not details.get("policy"):
        if "learned_from" not in ways or not learned.get("from") or not learned.get("to"):
            problems.append("a choice needs a 'learned_from' link and 'learned_period', or a 'policy'")

    # Links to other notes
    for link in links:
        target = home(root, company) / str(link.get("note", "")).lstrip("/")
        rule = rules["links"].get(link.get("how"))
        if not rule:
            problems.append(f"'{link.get('how')}' is not a link in types-of-learning.md")
            continue
        if not link.get("why"):
            problems.append(f"the link to {link['note']} does not say why")
        if target.parent.name not in KINDS or not target.is_file():
            problems.append(f"it links to {link.get('note')}, which is not a live note")
            continue
        other = read(target)[0]
        other_kind = (other.get("x-brain") or {}).get("kind")
        if other.get("status") != "stable" and header["status"] != "draft":
            problems.append(f"it links to {link['note']}, which is not live")
        if (rule["from"] != "any" and details["kind"] not in rule["from"]) or (
                rule["to"] != "any" and other_kind not in rule["to"]):
            problems.append(f"a '{details['kind']}' note cannot use '{link['how']}' for a '{other_kind}' note")
    return problems


def check_subjects(root, company=SAMPLE):
    """Each subject has one live note, and every name leads to one subject."""
    problems, homes, owner = [], {}, {}
    for _, path, header in notes(root, company):
        if header["status"] == "deprecated":
            continue
        subject = header["x-brain"]["subject"]
        homes.setdefault(subject, []).append(path.name)
        for name in header["x-brain"]["also_called"]:
            if owner.setdefault(str(name).lower(), subject) != subject:
                problems.append(f"the name '{name}' is used for both '{owner[str(name).lower()]}' and '{subject}'")
    return problems + [f"subject '{subject}' has more than one live note: {', '.join(files)}"
                       for subject, files in homes.items() if len(files) > 1]


def check_skill(root, rules):
    """Every guide has its sections. Returns (problems, reminders)."""
    skill = root / "skill"
    problems = [f"{path.relative_to(root)}: the section '{name}' is missing or empty"
                for path in sorted((skill / "prompts").glob("*.md"))
                for name in rules["guide_sections"] if not sections(read(path)[1]).get(name, "").strip()]
    last = read(skill / "last-skill-check.md")[0]
    changed = last["fingerprint"] != fingerprint(skill)
    return problems, ["the learning skill changed after its last check. "
                      "Follow the steps in skill/last-skill-check.md"] if changed else []


def check_approvals(root, company=SAMPLE):
    place = home(root, company).relative_to(root)
    disputed = {d["note"] for d in approvals(root, company)["disputes"]}
    problems = [f"{place}/{name}: {why}" for name, why in held_back(root, company).items() if name not in disputed]
    for old in approvals(root, company)["approvals"]:
        if old["state"] == "in use" and not (root / place / old["note"]).is_file():
            problems.append(f"{place}/{old['note']}: it is approved, but the file is gone")
    return problems


def check_jobs(root):
    """Every job has full instructions, and every setting points to a real job."""
    problems, ids = [], set()
    for job in settings(root / "code/automation/responsibilities.yaml")["responsibilities"]:
        ids.add(job.get("id"))
        problems += [f"responsibilities.yaml: {job.get('id')} is missing '{key}'" for key in
                     ("id", "skill", "starts_when", "needs", "finished_when", "if_blocked", "continues_when")
                     if not job.get(key)]
        if job.get("skill") and not (root / job["skill"]).is_file():
            problems.append(f"responsibilities.yaml: {job['skill']} does not exist")
    harness = root / "code/automation"
    used = [s["job"] for s in settings(harness / "sources.yaml")["sources"] or []]
    used += [d["task_skill"] for d in settings(harness / "calendar_sla.yaml")["deadlines"] or []]
    problems += [f"the job '{job}' is not in responsibilities.yaml" for job in sorted(set(used) - ids)]
    return problems


def check_runs(root, company=SAMPLE):
    """Every learning run has all its files, and its sources have not changed."""
    problems = []
    for run in sorted(home(root, company).with_name("learning-runs").glob("LR-*")):
        missing = [name for name in RUN_FILES if not (run / name).is_file()]
        problems += [f"{run.name}: {name} is missing" for name in missing]
        if "sources.md" not in missing:
            for source in read(run / "sources.md")[0].get("files") or []:
                path = root / source["file"]
                if not path.is_file():
                    problems.append(f"{run.name}: the source {source['file']} does not exist")
                elif fingerprint(path) != source["fingerprint"]:
                    problems.append(f"{run.name}: the source {source['file']} changed after it was used as proof")
        if "proposed.md" in missing or "decision.md" in missing:
            continue
        if read(run / "proposed.md")[0].get("status") == "not written yet":
            continue
        folder = Path(read(run / "decision.md")[0]["target"] or "").parent.name
        problems += [f"{run.name}/proposed.md: {problem}" for problem in
                     check_note(root, folder, (run / "proposed.md").read_text(encoding="utf-8"), company=company)]
    return problems


def check_names(root):
    """No file, file name or picture may hold a name from the private list."""
    listed = root / NAMES
    if not listed.is_file():
        return []
    names = [line.strip() for line in listed.read_text(encoding="utf-8").splitlines()
             if line.strip() and not line.startswith("#")]
    if not names:
        return []
    find_name = re.compile("|".join(rf"(?<![a-z]){re.escape(name)}(?![a-z])" for name in names), re.I)
    problems = []
    for path in sorted(root.rglob("*")):
        relative = path.relative_to(root)
        if not path.is_file() or relative.as_posix() == NAMES or set(relative.parts) & {".git", ".venv", "__pycache__"}:
            continue
        text = path.read_bytes().decode("utf-8", "ignore").replace("_", " ")
        hits = len(find_name.findall(text)) + len(find_name.findall(relative.as_posix().replace("_", " ")))
        if hits:
            problems.append(f"{relative}: holds a private name, {hits} time(s)")
    return problems


def check(root, today):
    """Return (problems, reminders)."""
    problems, reminders = check_names(root), []
    pages = [root / "README.md", *(path for folder in CHECKED for path in (root / folder).rglob("*.md"))]
    for path in sorted(pages):
        relative = path.relative_to(root)
        if any(part.startswith(".") or part == "handoffs" for part in relative.parts):
            continue
        text = path.read_text(encoding="utf-8")
        try:
            header, _ = split(text)
        except (yaml.YAMLError, ValueError) as error:
            problems.append(f"{relative}: cannot read the header ({error})")
            continue
        public = relative.parts[0] not in PRIVATE
        if path.name not in {"README.md", "index.md", "graph.md"} and relative.parts[0] not in {"guides"}:
            needed = ("name", "description") if path.name == "SKILL.md" else ("type", "title", "description")
            problems += [f"{relative}: missing '{key}'" for key in needed if not header.get(key)]
        prose = re.sub(r"```.*?```", "", text, flags=re.S)
        for target in LINK.findall(prose):
            if re.match(r"[a-z]+:|#", target):
                continue
            place = Path(os.path.normpath(path.parent / target.split("#")[0]))
            if public and any(place.is_relative_to(root / folder) for folder in PRIVATE):
                problems.append(f"{relative}: links to {target}, which is private and missing in the public repo")
            elif not place.exists():
                problems.append(f"{relative}: broken link to {target}")
    if problems:
        return problems, reminders
    rules = ontology(root)
    for company, (folder, path, header) in [(c, n) for c in companies(root) for n in notes(root, c)]:
        name = path.relative_to(root)
        found = check_note(root, folder, path.read_text(encoding="utf-8"), rules, company)
        problems += [f"{name}: {problem}" for problem in found]
        if found or header["status"] == "deprecated":
            continue
        if day(header["stale_after"]) <= today:
            reminders.append(f"{name}: past its check date. Check it, and the notes that depend on it")
        expected = header["x-brain"].get("expected_by")
        if header["x-brain"].get("state") == "open" and expected and day(expected) <= today:
            reminders.append(f"{name}: the expected date has passed. Mark it met, missed or closed")
    skill_problems, skill_reminders = check_skill(root, rules)
    problems += skill_problems
    reminders += skill_reminders
    if not problems:
        problems += check_jobs(root)
        for company in companies(root):
            problems += check_subjects(root, company) + check_runs(root, company) + check_approvals(root, company)
    if not problems:
        for company in companies(root):
            for name, build in (("index.md", build_index), ("graph.md", build_graph)):
                path = home(root, company) / name
                if not path.exists() or path.read_text(encoding="utf-8") != build(root, company):
                    problems.append(f"{path.relative_to(root)} is out of date. "
                                    f"Run: python3 code/tools/brain.py --team {company} index")
    return problems, reminders


# ---------- find ----------

def matches(root, words, company=SAMPLE):
    """The notes people mean by these words, plus the notes one link away."""
    words = words.strip().lower()
    live, links = live_links(root, company)
    found = {name for name, header in live.items()
             if words in [header["x-brain"]["subject"], *(str(n).lower() for n in header["x-brain"]["also_called"])]}
    near = {b for a, _, b in links if a in found} | {a for a, _, b in links if b in found}
    return found | near


def find(root, task=None, date=None, comparison=None, subject=None, company=SAMPLE, drafts=False, ended=False):
    """Notes that are approved, in date, and allowed for this job.

    Drafts, and expectations that have ended, come back only if you ask for them.
    """
    held, date = held_back(root, company), date or dt.date.today()
    wanted, rules = matches(root, subject, company) if subject else None, ontology(root)
    for folder, path, header in notes(root, company):
        if header.get("status") not in ({"stable", "draft"} if drafts else {"stable"}) or check_note(
                root, folder, path.read_text(encoding="utf-8"), rules, company):
            continue
        details = header["x-brain"]
        if f"{folder}/{path.name}" in held or (details.get("state") in ENDED and not ended):
            continue
        if task and not {task, "all"} & set(details["scope"]["jobs"]):
            continue
        if details["comparison"] not in {"any", comparison}:
            continue
        if wanted is not None and f"/{folder}/{path.name}" not in wanted:
            continue
        valid = details.get("valid") or {}
        if valid and not day(valid["from"]) <= date <= day(valid["to"]):
            continue
        yield path, header, day(header["stale_after"]) <= date


# ---------- trial ----------

def make_live(text, checker, now):
    """Turn a draft into a live note, with the name of who checked it."""
    stamp = now.strftime("%Y-%m-%dT%H:%M:%SZ")
    return text.replace("\nstatus: draft\n",
                        f'\nstatus: stable\nverified: {{by: "{checker}", at: "{stamp}"}}\n', 1)


def live_target(root, run, company=SAMPLE):
    """The live note that a run wants to change."""
    decision = read(run / "decision.md")[0]
    brain = home(root, company).resolve()
    live = (root / decision["target"]).resolve()
    if live.parent.parent != brain or live.parent.name not in KINDS or live.suffix != ".md":
        raise Refused("the target must be a note in one of the four folders of this team's brain")
    if not live.is_file() and decision["live_fingerprint_at_start"] != "new":
        raise Refused("there is no such note. For a new one, write: live_fingerprint_at_start: new")
    return decision, live


def trial(root, run, out, now, company=SAMPLE):
    """Copy a = today's brain. Copy b = the same, with the proposed note.

    Only the files a draft needs are copied. Learning runs, the ledger and the
    answer key stay behind, so the agent cannot see the answer.
    """
    if out.exists():
        raise Refused(f"{out} already exists. Choose a new folder")
    if out == root or root in out.parents:
        raise Refused("choose a folder outside this repo, so the agent cannot find the answers")
    decision, _ = live_target(root, run, company)
    for name in ("a", "b"):
        copy = out / name
        for folder in (f"brain/{company}/notes", "report-agents", "code/tools",
                       "skill/references"):
            shutil.copytree(root / folder, copy / folder, ignore=shutil.ignore_patterns("__pycache__", "history", "graph.md"))
        for case in sorted((root / "examples" / company / "practice-cases").glob("case-*")):
            shutil.copytree(case, copy / "cases" / case.name)
        (copy / TRIAL_MARK).write_text("A copy for testing. Do not use it for real work.\n", encoding="utf-8")
    swapped = out / "b" / decision["target"]
    swapped.parent.mkdir(exist_ok=True)
    swapped.write_text(make_live((run / "proposed.md").read_text(encoding="utf-8"),
                                 "process:trial-copy", now), encoding="utf-8")
    write_safely(home(out / "b", company) / "index.md", build_index(out / "b", company))


# ---------- release ----------

def retire(text, live):
    """Mark an old version as replaced, and fix its links for the history folder.

    The history folder is one step down from the brain, like the live folders, so links
    to other folders still work. Links inside the same folder need the folder name.
    """
    text = text.replace("\nstatus: stable\n",
                        f"\nstatus: deprecated\nsuperseded_by: /{live.parent.name}/{live.name}\n", 1)
    return re.sub(r"\]\((?!\.\./|[a-z]+:|#|/)", f"](../{live.parent.name}/", text)


def release(root, run, now, company=SAMPLE):
    """Move an approved, tested proposal into the live brain. Refuse anything else."""
    if (run / "assignment.yaml").exists():
        raise Refused("assignment exercises stop at a private preview; they cannot use the legacy live release path")
    decision, live = live_target(root, run, company)
    brain = live.parent.parent
    proposal = run / "proposed.md"
    header, _ = read(proposal)
    review, test, approval = decision["review"], decision["test"], decision["approval"]
    author = header["generated"]["by"]
    simple_fact = review["result"] == "not needed" and live.parent.name == "knowledge" and review["notes"]
    if review["result"] != "pass" and not simple_fact:
        raise Refused(f"the review result is '{review['result']}', not 'pass'")
    if review["opened_the_proof"] is not True:
        raise Refused("the reviewer has not opened the proof")
    if review["still_open"]:
        raise Refused("the reviewer listed a problem that is still open")
    if test["result"] != "pass":
        raise Refused(f"the test result is '{test['result']}', not 'pass'")
    if approval["decision"] != "approved":
        raise Refused(f"the owner's decision is '{approval['decision']}', not 'approved'")
    if not str(approval["by"]).startswith("human:"):
        raise Refused("a person must approve the change ('human:...')")
    if not review["by"] or not test["by"] or author in {review["by"], test["by"], approval["by"]}:
        raise Refused("the author cannot review, test or approve their own change")
    current = fingerprint(proposal)
    if any(part["proposed_fingerprint"] != current for part in (review, test, approval)):
        raise Refused("the proposed text is not the text that was reviewed, tested and approved")
    if header.get("status") != "draft":
        raise Refused("the proposed note should have the status 'draft'")
    if decision["live_fingerprint_at_start"] == "new":
        if live.exists():
            raise Refused("a note with this name is already live. Compare them and test again")
        if header["x-brain"]["version"] != 1:
            raise Refused("the version of a new note should be 1")
        text = make_live(proposal.read_text(encoding="utf-8"), approval["by"], now)
        problems = check_note(root, live.parent.name, text, company=company)
        if problems:
            raise Refused("; ".join(problems))
        live.parent.mkdir(exist_ok=True)
        write_safely(live, text)
        record(root, company, live, approval["by"], now, run.name)
        rebuild(root, company)
        return live
    if fingerprint(live) != decision["live_fingerprint_at_start"]:
        raise Refused("the live note changed after this proposal was written. Compare them and test again")
    name = f"{live.parent.name}/{live.name}"
    if name in held_back(root, company):
        raise Refused(f"the live note cannot be replaced yet: {held_back(root, company)[name]}")
    old_header, _ = read(live)
    old = old_header["x-brain"]["version"]
    last = max([old, *(a["version"] for a in approvals(root, company)["approvals"] if a["note"] == name)])
    if header["x-brain"]["version"] != last + 1:
        raise Refused(f"the new version should be {last + 1}")

    text = make_live(proposal.read_text(encoding="utf-8"), approval["by"], now)
    problems = check_note(root, live.parent.name, text, company=company)
    if problems:
        raise Refused("; ".join(problems))

    history = brain / "history"
    history.mkdir(exist_ok=True)
    kept = retire(live.read_text(encoding="utf-8"), live)
    write_safely(history / f"{live.stem}.v{old}.md", kept)
    write_safely(live, text)
    record(root, company, live, approval["by"], now, run.name)
    rebuild(root, company)
    return live


def person(by):
    if not re.fullmatch(r"human:\S+", by or ""):
        raise Refused("only a person can do this. Use --by human:NAME")


def note_at(root, company, path):
    path = path.resolve()
    if path.parent.parent != home(root, company).resolve() or path.parent.name not in KINDS or not path.is_file():
        raise Refused(f"{path.name} is not a note in brain/{company}/notes")
    return path, f"{path.parent.name}/{path.name}"


def approve(root, path, by, now, company=SAMPLE):
    """A person checked a draft against its sources. Make it live, and save its fingerprint."""
    person(by)
    live, name = note_at(root, company, path)
    header, _ = read(live)
    if in_use(approvals(root, company), name):
        raise Refused("this note is already live. Change it with a learning run, not by hand")
    if header["generated"]["by"] == by and header["status"] == "draft":
        raise Refused("the author cannot approve their own note")
    before = live.read_text(encoding="utf-8")
    text = make_live(before, by, now)
    problems = check_note(root, live.parent.name, text, company=company)
    if problems:
        raise Refused("; ".join(problems))
    write_safely(live, text)
    record(root, company, live, by, now, "checked by a person")
    rebuild(root, company)
    return live


def undo(root, path, by, now, company=SAMPLE):
    """Bring back the version before. The saved fingerprint proves that the text is the same."""
    person(by)
    live, name = note_at(root, company, path)
    log = approvals(root, company)
    current = in_use(log, name)
    older = [a for a in log["approvals"] if a["note"] == name and a["state"] == "replaced"]
    if not current or not older:
        raise Refused("there is no version before this one")
    history, last = live.parent.parent / "history", older[-1]
    saved = history / f"{live.stem}.v{last['version']}.md"
    if not saved.is_file():
        raise Refused(f"{saved.name} is missing from the history folder")
    text = saved.read_text(encoding="utf-8").replace(
        f"\nstatus: deprecated\nsuperseded_by: /{name}\n", "\nstatus: stable\n", 1)
    text = text.replace(f"](../{live.parent.name}/", "](")
    if hashlib.sha256(text.encode()).hexdigest() != last["fingerprint"]:
        raise Refused("the saved version is not the text that was approved")
    write_safely(history / f"{live.stem}.v{current['version']}.undone.md",
                 retire(live.read_text(encoding="utf-8"), live))
    write_safely(live, text)
    current["state"] = "undone"
    last["state"] = "in use"
    save_approvals(root, company, log)
    rebuild(root, company)
    return live


def dispute(root, path, by, why, now, company=SAMPLE):
    """Hide a note while people disagree about it. Anyone may raise this."""
    _, name = note_at(root, company, path)
    log = approvals(root, company)
    if any(d["note"] == name for d in log["disputes"]):
        raise Refused("this note is already disputed")
    log["disputes"].append({"note": name, "why": why.replace("|", "/"), "by": by,
                            "at": now.strftime("%Y-%m-%dT%H:%M:%SZ")})
    save_approvals(root, company, log)


def settle(root, path, by, company=SAMPLE):
    person(by)
    _, name = note_at(root, company, path)
    log = approvals(root, company)
    if not any(d["note"] == name for d in log["disputes"]):
        raise Refused("nobody disputes this note")
    log["disputes"] = [d for d in log["disputes"] if d["note"] != name]
    save_approvals(root, company, log)


# ---------- a new team, a new run ----------

def copy_templates(source, target, words):
    for page in sorted(source.rglob("*.md")):
        text = page.read_text(encoding="utf-8")
        for name, value in words.items():
            text = text.replace("{" + name + "}", value)
        place = target / page.relative_to(source)
        place.parent.mkdir(parents=True, exist_ok=True)
        write_safely(place, text)


def start(root, name, today):
    """Empty folders and pages for a new team. Nothing from any other team is copied."""
    if not SLUG.fullmatch(name):
        raise Refused("use small letters, numbers and dashes, such as sales-team")
    team = root / "brain" / name
    if team.exists():
        raise Refused(f"brain/{name} already exists")
    for folder in KINDS:
        (team / "notes" / folder).mkdir(parents=True)
    (team / "learning-runs").mkdir()
    (root / "examples" / name).mkdir(parents=True, exist_ok=True)
    copy_templates(root / TEMPLATES / "team", team, {"team": name, "today": today.isoformat()})
    save_approvals(root, name, {"approvals": [], "disputes": []})
    rebuild(root, name)
    return team


def learn(root, title, today, company):
    """A new learning run, with the next free number."""
    runs = home(root, company).with_name("learning-runs")
    runs.mkdir(exist_ok=True)
    used = [int(match[1]) for path in runs.iterdir() if (match := re.fullmatch(r"LR-(\d+)", path.name))]
    run = runs / f"LR-{max(used, default=0) + 1:03d}"
    copy_templates(root / TEMPLATES / "run", run, {"run": run.name, "team": company, "today": today.isoformat(),
                                                   "title": title.replace('"', "'").replace("\n", " ")})
    return run


def pick_team(root, asked, path):
    """The team a command is about: the one asked for, the one in the path, or the only one."""
    teams = companies(root)
    if asked:
        if asked not in teams:
            raise Refused(f"there is no brain/{asked}. Teams here: {', '.join(teams) or 'none yet'}")
        return asked
    if path:
        for team in teams:
            if path.resolve().is_relative_to((root / "brain" / team).resolve()):
                return team
    if not teams:
        raise Refused("no team is set up yet. Run: python3 code/tools/brain.py start my-team")
    if len(teams) > 1:
        raise Refused(f"there is more than one team. Add --team and one of: {', '.join(teams)}")
    return teams[0]


def blank(root, kind):
    """An empty note with the right facts and sections."""
    rules = ontology(root)
    if kind not in rules["kinds"]:
        raise Refused(f"'{kind}' is not a kind. Choose one of: {', '.join(rules['kinds'])}")
    rule = rules["kinds"][kind]
    extra = {"expectation": '  state: open\n  expected_by: ""\n', "watch": "  state: open\n",
             "choice": '  learned_period: {from: "", to: ""}   # or policy: the name of the written rule\n'}.get(kind, "")
    if rule["folder"] == "memory":
        extra = '  valid: {from: "", to: ""}\n' + extra
    names = ["In short", *rule["sections"], *rules["every_note"][1:]]
    return (f"""---
type: {rule['type']}
title:
description:
status: draft
sources:
  - {{id: "", title: "", resource: "", version: ""}}
generated: {{by: "", at: ""}}
stale_after: ""
x-brain:
  kind: {kind}
  subject:
  also_called: []
  version: 1
  owner:
  scope: {{level: job, jobs: []}}
  comparison: any
{extra}  connected_to:
    - {{note: "", how: "", why: ""}}
---
""" + "".join(f"\n# {name}\n" for name in names))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path, default=ROOT, help=argparse.SUPPRESS)
    parser.add_argument("--team", "--company", dest="company", help="a folder in brain/, if there is more than one")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("start").add_argument("name")
    commands.add_parser("learn").add_argument("title")
    commands.add_parser("check")
    commands.add_parser("index")
    commands.add_parser("new").add_argument("kind")
    search = commands.add_parser("find")
    search.add_argument("--task", help="the report or job you are working on")
    search.add_argument("--date", type=dt.date.fromisoformat, help="the date of the work, such as 2026-12-31. Default: today")
    search.add_argument("--comparison", help="if the job allows only one kind of comparison, its name")
    search.add_argument("--drafts", action="store_true", help="also show notes no person has checked yet")
    search.add_argument("--ended", action="store_true", help="also show expectations that are met, missed or closed")
    search.add_argument("--subject", help="an everyday name, such as headcount. Also finds connected notes")
    copies = commands.add_parser("trial")
    copies.add_argument("run", type=Path)
    copies.add_argument("out", type=Path)
    commands.add_parser("fingerprint").add_argument("path", type=Path)
    commands.add_parser("release").add_argument("run", type=Path)
    for name in ("approve", "undo", "dispute", "settle"):
        command = commands.add_parser(name)
        command.add_argument("note", type=Path)
        command.add_argument("--by", required=True, help="human:NAME")
        if name == "dispute":
            command.add_argument("--why", required=True)
    args = parser.parse_args(argv)
    root = args.root.resolve()
    try:
        if args.command not in {"start", "new", "fingerprint", "check"}:
            args.company = pick_team(root, args.company, getattr(args, "note", None) or getattr(args, "run", None))
    except Refused as reason:
        print(f"Refused: {reason}.")
        return 1

    if args.command == "check":
        problems, reminders = check(root, dt.date.today())
        for line in reminders:
            print("REVIEW ", line)
        for line in problems:
            print("PROBLEM", line)
        print("All good." if not problems else f"{len(problems)} problem(s) found.")
        return 1 if problems else 0
    if args.command == "index":
        rebuild(root, args.company)
        print("The list and the map are rebuilt.")
    elif args.command == "find":
        count = 0
        for path, header, overdue in find(root, args.task, args.date, args.comparison, args.subject,
                                          args.company, args.drafts, args.ended):
            count += 1
            warning = "  [draft: no person has checked it]" if header["status"] == "draft" else ""
            warning += "  [past its check date: check before use]" if overdue else ""
            print(f"{path.relative_to(root)}  ({header['x-brain']['kind']}, version {header['x-brain']['version']}){warning}\n    {header['description']}")
        for name, why in held_back(root, args.company).items():
            print(f"NOT USED  {name}: {why}")
        if not count:
            print("No approved note fits. Work from the team's own files, and say what is unknown.")
    elif args.command == "fingerprint":
        print(fingerprint(args.path))
    else:
        now = dt.datetime.now(dt.timezone.utc)
        try:
            if args.command == "start":
                team = start(root, args.name, dt.date.today()).relative_to(root).as_posix()
                print(f"Ready: {team}\n\n1. Fill in {team}/topics.md and {team}/brief.md.\n"
                      f"2. Put your files in examples/{args.name}/.\n"
                      "3. Tell your AI agent: Follow skill/SKILL.md. Define the responsibility and evidence for my first assignment.")
            elif args.command == "learn":
                print(f"Ready: {learn(root, args.title, dt.date.today(), args.company).relative_to(root).as_posix()}")
            elif args.command == "new":
                print(blank(root, args.kind), end="")
            elif args.command == "trial":
                trial(root, args.run.resolve(), args.out.resolve(), now, args.company)
                print(f"Made {args.out}/a (today's brain) and {args.out}/b (with the proposed note).")
            elif args.command == "approve":
                print(f"Approved: {approve(root, args.note, args.by, now, args.company).relative_to(root)}")
            elif args.command == "undo":
                live = undo(root, args.note, args.by, now, args.company)
                print(f"Back to version {read(live)[0]['x-brain']['version']}: {live.relative_to(root)}")
            elif args.command == "dispute":
                dispute(root, args.note, args.by, args.why, now, args.company)
                print("Saved. The search hides this note until a person settles it.")
            elif args.command == "settle":
                settle(root, args.note, args.by, args.company)
                print("Saved. The search uses this note again.")
            else:
                live = release(root, args.run.resolve(), now, args.company)
                print(f"Released: {live.relative_to(root)}")
        except Refused as reason:
            print(f"Refused: {reason}.")
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
