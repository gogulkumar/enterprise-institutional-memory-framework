"""A new team, on a new computer, with none of our files. The work here is customer support, not finance."""
import datetime as dt
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "code/tools"))
import brain  # noqa: E402

NOW = dt.datetime(2030, 3, 4, 9, 0, tzinfo=dt.timezone.utc)
TEAM = "support-team"
NOTE = """---
type: {type}
title: {title}
description: {title}
status: draft
sources:
  - {{id: one, title: Reviewed reply, resource: "no link: local file examples/support-team/reviewed.md", version: "4 March 2030"}}
generated: {{by: "learning-skill/2", at: "2030-03-04T09:00:00Z"}}
stale_after: "2031-03-04"
x-brain:
  kind: {kind}
  subject: {subject}
  also_called: [{name}]
  version: 1
  owner: support-lead
  scope: {{level: job, jobs: [support-replies]}}
  comparison: any
{extra}  connected_to: {links}
---
{body}"""


def note(kind, rule, subject, name, rules, extra="", links="[]"):
    body = "".join(f"\n# {section}\n\nSome plain words.\n" for section in rules["every_note"] + rule["sections"])
    return NOTE.format(type=rule["type"], title=name.capitalize(), kind=kind, subject=subject, name=name,
                       extra=extra, links=links, body=body)


class FreshStartTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name).resolve() / "a folder with spaces"
        shutil.copytree(REPO, self.root, ignore=shutil.ignore_patterns(
            "node_modules", ".git", "brain", "examples", "private-names.txt", "__pycache__", "*.db*", "handoffs", ".venv"))

    def tool(self, *words):
        done = subprocess.run([sys.executable, str(self.root / "code/tools/brain.py"), *words],
                              capture_output=True, text=True, encoding="utf-8", cwd=self.root.parent)
        return done.returncode, done.stdout + done.stderr

    def test_a_new_copy_is_clean_and_explains_the_first_step(self):
        self.assertEqual(self.tool("check"), (0, "All good.\n"))
        code, said = self.tool("find")
        self.assertEqual(code, 1)
        self.assertIn("brain.py start my-team", said)

    def test_start_makes_an_empty_team_with_nothing_of_ours(self):
        self.assertEqual(self.tool("start", TEAM)[0], 0)
        self.assertEqual(self.tool("check"), (0, "All good.\n"))
        self.assertIn("No approved note fits", self.tool("find", "--subject", "anything")[1])
        self.assertEqual(list(brain.notes(self.root, TEAM)), [])
        for page in (self.root / "brain" / TEAM).rglob("*.md"):
            self.assertNotRegex(page.read_text(encoding="utf-8"), r"\{(team|run|today|title)\}|(?i:finance|forecast|hiring)")
        self.assertIn("already exists", self.tool("start", TEAM)[1])
        self.assertIn("small letters", self.tool("start", "../outside")[1])

    def test_learn_opens_numbered_runs_with_every_page(self):
        self.tool("start", TEAM)
        for number in ("LR-001", "LR-002"):
            code, said = self.tool("learn", 'Why did the "first line" change?')
            self.assertEqual(code, 0, said)
            self.assertIn(number, said)
        run = self.root / "brain" / TEAM / "learning-runs/LR-002"
        self.assertEqual({page.name for page in run.iterdir()}, {"run.json", "gates", "transfers"})
        self.assertEqual(self.tool("check"), (0, "All good.\n"))

    def test_live_write_shortcuts_are_disabled(self):
        self.tool("start", TEAM)
        for command in ("release", "trial", "approve", "undo"):
            with self.assertRaises(brain.Refused):
                if command == "trial": brain.trial(self.root, self.root, self.root / "out", NOW, TEAM)
                elif command == "release": brain.release(self.root, self.root, NOW, TEAM)
                else: getattr(brain,command)(self.root,self.root,"human:owner",NOW,TEAM)

    def test_with_two_teams_the_tool_asks_which_one(self):
        self.tool("start", TEAM)
        self.tool("start", "web-shop")
        self.assertIn("more than one team", self.tool("find")[1])
        self.assertEqual(self.tool("--team", "web-shop", "find")[0], 0)

    def test_the_same_text_has_the_same_fingerprint_on_every_computer(self):
        one, two = self.root / "one.md", self.root / "two.md"
        one.write_bytes(b"first\nsecond\n")
        two.write_bytes(b"first\r\nsecond\r\n")
        self.assertEqual(brain.fingerprint(one), brain.fingerprint(two))

    def test_the_instructions_do_not_carry_our_own_case(self):
        ours = re.compile(r"sample-company|public-company|LR-042|LR-101|finance-lead|weekly-commentary|"
                          r"\$\d|forecast_vs_forecast|latest_only", re.I)
        pages = [self.root / "skill/SKILL.md", *(self.root / "skill/prompts").glob("*.md"),
                 *(self.root / "skill/templates").rglob("*.md"), self.root / "skill/references/questions.md",
                 self.root / "skill/references/evidence-card.md", *(self.root / "report-agents").rglob("*.md"),
                 *(self.root / "code/automation").glob("*.yaml")]
        for page in pages:
            self.assertEqual(ours.findall(page.read_text(encoding="utf-8")), [], page.name)

    def test_every_kind_is_defined_and_its_reference_is_reachable_from_the_front_page(self):
        page = (self.root / "skill/references/types-of-learning.md").read_text(encoding="utf-8")
        definitions = page.split("## Definitions")[1].split("## Which kind is it?")[0]
        for kind in brain.ontology(self.root)["kinds"]:
            self.assertRegex(definitions, rf"\| \*\*{kind}\*\* \| .+ \| .+ \|")
        front = (self.root / "README.md").read_text(encoding="utf-8")
        # The README tells the product story; the linked reference owns all kind definitions.
        links = re.findall(r"\[[^\]]*\]\(([^)]+)\)", front)
        self.assertIn("skill/references/types-of-learning.md", [link.split("#", 1)[0] for link in links])

    def test_there_is_one_readme_and_its_pictures_are_here(self):
        self.assertEqual([p.relative_to(self.root).as_posix() for p in self.root.rglob("*")
                          if p.name.lower().startswith("readme")], ["README.md"])
        pictures = re.findall(r"!\[[^\]]*\]\(([^)]+)\)", (self.root / "README.md").read_text(encoding="utf-8"))
        self.assertTrue(pictures)
        # Count and wording can evolve with the story; broken/invalid assets cannot.
        for picture in pictures:
            image = self.root / picture
            self.assertTrue(image.is_file(), picture)
            if image.suffix == ".svg":
                from xml.etree import ElementTree
                self.assertEqual(ElementTree.parse(image).getroot().tag,
                                 "{http://www.w3.org/2000/svg}svg", picture)


if __name__ == "__main__":
    unittest.main()
