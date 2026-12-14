#!/usr/bin/env python3
"""Draw the pictures in images/. Everything in them is made up, or has no names and no real figures.

  python3 code/tools/draw_images.py
"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "images"
INK, SOFT, GRID, AXIS, PAGE = "#191919", "#666666", "#e7e7e7", "#c2c2c2", "#ffffff"
BLUE, ORANGE, GRAY = "#257de0", "#f47230", "#9a9a9a"
NAVY, GOOD, BAD = "#10233f", "#006c10", "#c22f30"
FONT = "Helvetica,Arial,sans-serif"


def text(x, y, words, size=20, color=INK, weight=400, anchor="start", font=None, extra=""):
    family = f' font-family="{font}"' if font else ""
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" '
            f'text-anchor="{anchor}"{family} {extra}>{escape(words)}</text>')


def lines(x, y, rows, size=20, step=None, **style):
    return "".join(text(x, y + i * (step or size * 1.4), row, size, **style) for i, row in enumerate(rows))


def box(x, y, w, h, fill=PAGE, line="none", r=14, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{line}" {extra}/>'


def rule(x1, y1, x2, y2, color=AXIS, width=1, extra=""):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}" {extra}/>'


def dot(x, y, color, r=9):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}" stroke="{PAGE}" stroke-width="2"/>'


def arrow(x1, y1, x2, y2, color=SOFT, width=2.5):
    return rule(x1, y1, x2, y2, color, width, 'marker-end="url(#tip)" stroke-linecap="round"')


def mark(x, y, good):
    """A tick or a cross, so the meaning never depends on color alone."""
    path = "M-6 0 L-2 5 L7 -6" if good else "M-5 -5 L5 5 M5 -5 L-5 5"
    return (f'<g transform="translate({x} {y})"><circle r="14" fill="{GOOD if good else BAD}"/>'
            f'<path d="{path}" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')


def save(name, width, height, title, parts, page=PAGE):
    defs = ('<defs><marker id="tip" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" '
            f'orient="auto-start-reverse"><path d="M1 1 L9 5 L1 9" fill="none" stroke="{SOFT}" stroke-width="1.8" '
            'stroke-linecap="round"/></marker></defs>')
    (OUT / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" '
        f'role="img" aria-label="{escape(title, quote=True)}" font-family="{FONT}"><title>{escape(title)}</title>{defs}'
        f'{box(0.5, 0.5, width - 1, height - 1, page, GRID, 18)}{"".join(parts)}</svg>\n', encoding="utf-8")


PHASES = [("NOTICE", BLUE, "#f3f8fe"), ("UNDERSTAND", "#e0601f", "#fff5ef"), ("PROVE", "#00957b", "#eff9f6"), ("USE", "#6a4ce2", "#f6f4fe")]


def ring(x, y, r, words=True):
    """The loop as four arcs, one for each phase."""
    from math import cos, radians, sin
    point = lambda angle, radius=r: (x + radius * cos(radians(angle)), y + radius * sin(radians(angle)))
    parts = []
    for i, (name, color, _) in enumerate(PHASES):
        start, end = -90 + i * 90 + 7, -90 + (i + 1) * 90 - 11
        (x1, y1), (x2, y2) = point(start), point(end)
        parts.append(f'<path d="M{x1:.1f} {y1:.1f} A{r} {r} 0 0 1 {x2:.1f} {y2:.1f}" stroke="{color}" stroke-width="30" fill="none"/>')
        (a, b), (c, d), (e, f) = point(end, r - 27), point(end + 9, r), point(end, r + 27)
        parts.append(f'<path d="M{a:.1f} {b:.1f} L{c:.1f} {d:.1f} L{e:.1f} {f:.1f} Z" fill="{color}"/>')
        if words:
            (tx, ty), side = point((start + end) / 2, r + 40), "start" if i < 2 else "end"
            parts.append(text(round(tx), round(ty) + 8, name.capitalize(), 24, "#ffffff", 700, side))
    return "".join(parts)


def hero():
    save("hero", 1200, 520, "The Institutional Learning Loop: notice, understand, prove, use.", [
        text(64, 136, "THE INSTITUTIONAL LEARNING LOOP", 17, "#ffb08a", 700, extra="letter-spacing='2'"),
        lines(64, 208, ["AI that learns", "how your best", "people decide."], 56, 66, color="#ffffff", weight=700),
        lines(64, 404, ["It finds the reason behind a change, tests the lesson,", "and asks a person before anyone uses it."], 20, 30, color="#c9d6ea"),
        ring(880, 262, 140), lines(880, 256, ["One", "lesson"], 27, 32, color="#ffffff", weight=700, anchor="middle")], NAVY)


def problem():
    parts = [text(48, 60, "The same correction, again and again", 30, INK, 700),
             text(48, 92, "The AI sees that its work was changed. Nobody tells it why.", 18, SOFT)]
    for i, week in enumerate(("Week 1", "Week 2", "Week 3")):
        x = 48 + i * 376
        parts += [text(x, 138, week, 20, INK, 700), box(x, 154, 352, 62, "#f4f4f4", GRID, 10), text(x + 18, 192, "The AI makes a mistake", 19, INK),
                  arrow(x + 176, 218, x + 176, 238), box(x, 244, 352, 62, PHASES[0][2], GRID, 10), text(x + 18, 282, "A person corrects it", 19, INK),
                  arrow(x + 176, 308, x + 176, 328), box(x, 334, 352, 62, "#fdf0ef", BAD, 10), text(x + 18, 372, "The reason is lost", 19, BAD, 700), mark(x + 318, 365, False)]
        if i < 2:
            parts.append(f'<path d="M{x + 352} 365 H{x + 364} V185 H{x + 371}" stroke="{SOFT}" stroke-width="2.5" fill="none" marker-end="url(#tip)"/>')
    parts.append(text(600, 440, "The person pays for the same lesson every week. The AI never learns it.", 20, INK, 700, "middle"))
    save("the-problem", 1200, 470, "Each week the AI makes a mistake, a person corrects it, and the reason is lost.", parts)


def loop():
    steps = [[("Something new arrives", ["An edit, a file, an answer,", "or a date that is due."]),
              ("Compare", ["What is different, and why?", "Only style? Stop here."]),
              ("Save the starting point", ["What did the agent know", "before? We need a fair test."])],
             [("Name the kind", ["A fact, an event, a choice?", "Each kind has its own prompt."]),
              ("Find the reason", ["Six ways to look. It also hunts", "for a case that breaks the idea."]),
              ("Ask one question", ["Only what the files", "cannot answer."])],
             [("Find what is missing", ["Does it know only what", "changed, or also why?"]),
              ("Test on something new", ["Wrong? Back to step 5,", "or drop the idea."]),
              ("A person approves", ["The agent can never", "approve its own idea."])],
             [("Save and connect", ["Linked to related lessons,", "and protected from changes."]),
              ("Use it", ["The next report gets only", "approved, up-to-date lessons."]),
              ("Check again", ["Is it old? Did something", "break it? Back to step 1."])]]
    parts = [text(48, 60, "The learning loop, from the first signal to the last check", 30, INK, 700)]
    width, gap, high = 296, 22, 124
    for row, ((name, color, wash), cards) in enumerate(zip(PHASES, steps)):
        y = 92 + row * 160
        parts += [box(48, y, 164, high, color), text(130, y + 70, name, 18, "#ffffff", 700, "middle", extra="letter-spacing='1'")]
        for i, (head, rows) in enumerate(cards):
            x = 232 + i * (width + gap)
            parts += [box(x, y, width, high, wash, GRID), f'<circle cx="{x + 30}" cy="{y + 32}" r="16" fill="{color}"/>',
                      text(x + 30, y + 38, str(row * 3 + i + 1), 16, "#ffffff", 700, "middle"),
                      text(x + 56, y + 39, head, 19, INK, 700), lines(x + 18, y + 74, rows, 17, 25, color=SOFT)]
            if i < 2:
                parts.append(arrow(x + width + 2, y + 62, x + width + gap - 3, y + 62))
        if row < 3:
            parts.append(f'<path d="M1016 {y + high} V{y + high + 18} H380 V{y + 156}" stroke="{SOFT}" stroke-width="2.5" fill="none" marker-end="url(#tip)"/>')
    save("the-learning-loop", 1200, 728, "Twelve steps in four phases: notice, understand, prove and use. The last step leads back to the first.", parts)


def ecosystem():
    def group(x, y, w, h, name, color, wash):
        return box(x, y, w, h, wash, GRID) + text(x + 20, y + 34, name, 16, color, 700, extra="letter-spacing='1'")

    def item(x, y, w, head, body):
        return box(x, y, w, 62, PAGE, GRID, 10) + text(x + 16, y + 26, head, 18, INK, 700) + text(x + 16, y + 48, body, 15, SOFT)
    deep = ["#1b64be", "#b8480f", "#006b58", "#5238c4"]
    parts = [text(48, 60, "Everything around the loop", 30, INK, 700),
             group(48, 92, 1104, 112, "PEOPLE STAY IN CHARGE", deep[2], PHASES[2][2])]
    for i, (head, body) in enumerate((("Reviewer", "explains why they changed it"), ("Tester", "checks it on new cases"), ("Owner", "approves it, or says no"))):
        parts += [text(330 + i * 278, 142, head, 19, INK, 700), text(330 + i * 278, 168, body, 16, SOFT)]
    parts += [group(48, 240, 316, 338, "WHAT GOES IN", deep[0], PHASES[0][2]), group(836, 240, 316, 338, "THE BRAIN", deep[3], PHASES[3][2])]
    for i, (head, body) in enumerate((("Reviewed drafts", "what a person changed"), ("Tables and files", "where the numbers sit"), ("Calls and documents", "what was said, and when"), ("Answers from people", "what no file can tell"))):
        parts.append(item(68, 288 + i * 71, 276, head, body))
    for i, (head, body) in enumerate((("Knowledge", "what is true"), ("Memory", "what happened, what we expect"), ("Playbooks", "how we do it"), ("Judgment", "what we choose, and why"))):
        parts.append(item(856, 288 + i * 71, 276, head, body))
    parts += [box(412, 240, 376, 338, NAVY), text(600, 284, "THE LEARNING SKILL", 18, "#ffb08a", 700, "middle", extra="letter-spacing='1.5'"),
              text(600, 314, "six prompts, one for each way of learning", 16, "#c9d6ea", 400, "middle")]
    for i, name in enumerate(("Tables", "Knowledge", "Memory", "Expectations", "Judgment", "Playbooks")):
        x, y = 436 + (i % 2) * 168, 340 + (i // 2) * 60
        parts += [box(x, y, 160, 46, "#1d3a63", r=10), text(x + 80, y + 30, name, 18, "#ffffff", 700, "middle")]
    parts += [text(600, 552, "Notice · Understand · Prove · Use", 17, "#ffffff", 400, "middle"),
              arrow(366, 409, 408, 409), arrow(790, 409, 832, 409), arrow(600, 206, 600, 236),
              group(412, 620, 740, 84, "REPORT AGENTS", deep[1], PHASES[1][2]), text(432, 682, "use the brain to write the next report, and a person reviews it again", 17, SOFT),
              arrow(994, 580, 994, 616), f'<path d="M410 662 H206 V584" stroke="{SOFT}" stroke-width="2.5" fill="none" marker-end="url(#tip)"/>',
              box(48, 736, 1104, 58, "#f6f6f6", GRID), text(68, 772, "SAFETY", 16, SOFT, 700, extra="letter-spacing='1'"),
              text(176, 772, "Approved lessons are protected  ·  Old ones get checked  ·  Disputed ones are hidden  ·  Any change can be undone", 17, INK)]
    save("the-ecosystem", 1200, 822, "People, inputs, the learning skill, the brain, report agents and safety, and how they connect.", parts)


def kinds():
    columns = [("Knowledge", "What is true, for now?", ["Tables: what one row means", "Joins: how tables fit", "Metrics: how a number is built", "Words people misread", "How the business works", "Rules already decided", "Parts of the business", "Where a number comes from"]),
               ("Memory", "What belongs to a time?", ["Events: what happened", "Our best explanation today", "Expectations: what we believe", "will happen, and by when", "Open questions"]),
               ("Playbooks", "How do we do it?", ["What you need first", "The steps, in order", "How to check the result", "What to do when it fails"]),
               ("Judgment", "What should we choose?", ["What to raise", "What to leave out", "What goes first", "When to stop looking"])]
    parts = [text(48, 60, "What it can learn", 30, INK, 700), text(48, 92, "Every lesson gets one place, so people and agents can find it again.", 18, SOFT)]
    width, gap = 264, 16
    color, wash = BLUE, PHASES[0][2]
    for i, (name, ask, rows) in enumerate(columns):
        x = 48 + i * (width + gap)
        parts += [box(x, 120, width, 396, wash, GRID), box(x, 120, width, 8, color, r=4), text(x + 20, 166, name, 24, INK, 700), text(x + 20, 194, ask, 17, SOFT)]
        for k, row in enumerate(rows):
            parts.append(text(x + 38, 234 + k * 35 - (9 if row[0].islower() else 0), row, 16, INK))
            if not row[0].islower():
                parts.append(f'<circle cx="{x + 25}" cy="{228 + k * 35}" r="4" fill="{color}"/>')
    save("what-it-can-learn", 1200, 544, "Knowledge, memory, playbooks and judgment, with what each one holds.", parts)


def depth():
    levels = [("See", ["What changed?"], "$18M replaced", "$180M."), ("Understand", ["What does it mean?"], "We are $6M over", "the limit."),
              ("Explain", ["Why did it matter?"], "Someone had to", "decide."), ("Tell apart", ["When would it differ?"], "If another cost", "falls, stay quiet."),
              ("Reuse", ["Does it work elsewhere?"], "A supplier cost", "breaks the limit too.")]
    shades = ["#9dc8f7", "#6aabf1", "#338ced", "#1b64be", "#0f4a96"]
    parts = [text(48, 60, "How deep it learns", 30, INK, 700), text(48, 92, "Copying an edit stops at the first step. A real lesson has to reach the last one.", 18, SOFT)]
    width = 212
    for i, (name, ask, one, two) in enumerate(levels):
        x, top = 48 + i * (width + 11), 330 - i * 46
        parts += [box(x, top, width, 452 - top, shades[i], r=10),
                  text(x + 18, top + 38, f"{i + 1}. {name}", 22, INK if i < 2 else "#ffffff", 700), text(x + 18, top + 66, ask[0], 16, INK if i < 2 else "#ffffff")]
        parts += [text(x + 4, 484, one, 16, INK), text(x + 4, 506, two, 16, INK)]
    save("how-deep-it-learns", 1200, 538, "Five levels of learning: see, understand, explain, tell apart and reuse.", parts)


def yours():
    parts = [text(48, 60, "The skill brings the method. You bring the knowledge.", 30, INK, 700)]
    for x, head, (_, color, wash), rows in (
            (48, "THE SAME FOR EVERYONE", PHASES[0], ["How to investigate a change", "Which questions to ask", "What a good lesson must contain", "How to test it, and who approves it"]),
            (648, "ONLY FROM YOUR TEAM", PHASES[3], ["Your files and your brief", "Your words, numbers and rules", "What matters to your readers", "Your test, and your decision"])):
        parts += [box(x, 92, 504, 252, wash, GRID), box(x, 92, 504, 8, color, r=4), text(x + 28, 140, head, 17, INK, 700, extra="letter-spacing='1'")]
        for i, row in enumerate(rows):
            parts += [f'<circle cx="{x + 34}" cy="{176 + i * 42}" r="5" fill="{color}"/>', text(x + 52, 183 + i * 42, row, 20, INK)]
    parts += [f'<circle cx="600" cy="218" r="26" fill="{NAVY}"/>', text(600, 228, "+", 32, "#ffffff", 700, "middle"),
              text(600, 388, "It starts empty. Nothing from our own examples is inside.", 19, INK, 400, "middle")]
    save("yours-and-ours", 1200, 420, "The method is the same for everyone. Files, words, rules and decisions come only from your team.", parts)


def journey():
    stops = [("Notice", BLUE, ["One quarter, the CFO", "showed two profit", "margins. Usually, one."]), ("Understand", "#e0601f", ["Idea: two numbers when", "a one-time cost turns a", "rise into a fall."]),
             ("Predict", "#00957b", ["Wrote down what the", "next call should show,", "before opening it."]), ("Test", "#00957b", ["The next call showed", "one number. The idea", "was wrong."]),
             ("Decide", "#6a4ce2", ["The idea is not used.", "Three dated facts are", "kept as drafts."])]
    parts = [text(48, 60, "One real lesson, through the loop", 30, INK, 700), text(48, 92, "Learned from the public earnings calls of a large company", 18, SOFT), rule(100, 152, 1100, 152, AXIS, 3)]
    for i, (name, color, rows) in enumerate(stops):
        x = 140 + i * 230
        parts += [f'<circle cx="{x}" cy="152" r="24" fill="{color}" stroke="{PAGE}" stroke-width="4"/>', text(x, 159, str(i + 1), 20, "#ffffff", 700, "middle"),
                  text(x, 212, name, 21, INK, 700, "middle"), lines(x, 244, rows, 17, 25, color=SOFT, anchor="middle")]
    parts += [mark(140 + 3 * 230 + 34, 132, False), box(48, 336, 1104, 58, "#f6f6f6", GRID),
              text(600, 372, "The loop stopped a wrong idea before it became a rule.", 20, INK, 700, "middle")]
    save("one-lesson-through-the-loop", 1200, 424, "Notice, understand, predict, test and decide. The test proved the idea wrong, so it is not used.", parts)


def note():
    rows = [("Delayed customers are expected back", 25, INK, 700), ("Expectation   ·   Open   ·   Approved", 17, SOFT, 400)]
    parts = [text(48, 60, "One lesson is one page that anyone can read", 30, INK, 700),
             box(330, 96, 540, 372, "#fffdf7", AXIS, 10)]
    for i, (words, size, color, weight) in enumerate(rows):
        parts.append(text(362, 146 + i * 34, words, size, color, weight))
    parts += [rule(362, 200, 838, 200, GRID, 2),
              lines(362, 238, ["One customer group delayed its orders. We expect", "it back by the next forecast, on 29 January."], 19, 28),
              text(362, 314, "How this ends", 18, INK, 700),
              lines(362, 342, ["Back in the forecast: mark it met.", "Still missing: mark it missed, and ask why."], 18, 27, color=SOFT),
              text(362, 418, "Uses: our best explanation for the lower orders", 18, SOFT)]
    for x, y, head, body, to, anchor in (
            (296, 146, "What kind it is", ["14 kinds, so every", "note has one place"], (336, 180), "end"),
            (296, 262, "Where it came from", ["A link and a version", "for every source"], (336, 262), "end"),
            (296, 384, "What it connects to", ["So you know what", "to check again"], (336, 412), "end"),
            (904, 146, "Who checked it", ["A person, with", "a name and a date"], (864, 180), "start"),
            (904, 262, "When to check again", ["29 January"], (864, 262), "start"),
            (904, 384, "What would break it", ["It is a different", "customer group"], (864, 384), "start")):
        parts += [text(x, y, head, 18, INK, 700, anchor), lines(x, y + 25, body, 16, 22, color=SOFT, anchor=anchor)]
        parts.append(rule(x + (6 if anchor == "end" else -6), to[1] - 6 if to[1] == y else y - 6, to[0] - (6 if anchor == "end" else -6), to[1] - 6, BLUE, 2))
    save("what-a-lesson-looks-like", 1200, 500, "A note with its kind, sources, links, reviewer, check date and what would break it.", parts)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    hero(), problem(), loop(), ecosystem(), kinds(), depth(), journey(), yours(), note()
    print("Drawn:", ", ".join(sorted(path.name for path in OUT.glob("*.svg"))))
