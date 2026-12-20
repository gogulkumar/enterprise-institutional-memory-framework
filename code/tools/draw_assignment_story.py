#!/usr/bin/env python3
"""Draw the four README diagrams for the assignment learning story."""
from draw_images import OUT, NAVY, INK, SOFT, GRID, PAGE, BLUE, box, text, lines, arrow, save

TEAL, TEAL_WASH = "#087f78", "#edf8f6"
BLUE_WASH, AMBER, AMBER_WASH = "#eff5fd", "#a85a12", "#fff6eb"


def hero():
    save("assignment-hero", 1200, 350, "The Institutional Learning Loop: from experience to better independent work", [
        text(54, 68, "THE INSTITUTIONAL LEARNING LOOP", 17, "#9ddad6", 700, extra="letter-spacing='1.6'"),
        lines(54, 135, ["Learn from the work.", "Help the next agent do it better."], 44, 56, color=PAGE, weight=700),
        lines(54, 253, ["Define competence. Observe decisions. Test what carries forward.",
                        "A private learning method whose value must be demonstrated."], 21, 33, color="#ced9e8"),
    ], NAVY)


def distinction():
    cards = [
        ("REQUIRED COMPETENCE", "Learning Profile", ["What the assignment must resolve.", "What counts as sufficient evidence.", "What remains open to discovery."], BLUE, BLUE_WASH),
        ("OBSERVED PERFORMANCE", "One independent attempt", ["What was available and checked.", "What the agent did and produced.", "Where the evidence stops."], AMBER, AMBER_WASH),
        ("REUSABLE GUIDANCE", "The Brain", ["What can help future assignments.", "Its evidence, scope and boundaries.", "Whether its use actually helps."], TEAL, TEAL_WASH),
    ]
    parts = [text(42, 48, "Three things the learning process keeps distinct", 27, INK, 700)]
    for i, (label, title, body, color, wash) in enumerate(cards):
        x = 42 + i * 378
        parts.extend([box(x, 78, 360, 192, wash, GRID), text(x + 18, 109, label, 14, color, 700),
                      text(x + 18, 146, title, 23, INK, 700), lines(x + 18, 183, body, 16, 27, color=SOFT)])
    parts.append(text(600, 307, "A defined standard, a successful attempt and an approved lesson establish different things.", 18, INK, 400, "middle"))
    save("competence-attempt-guidance", 1200, 334, "Required competence, observed performance and reusable guidance have different roles", parts)


def cycle():
    stages = [
        ("SETUP", "Define the responsibility", ["Who relies on the work?", "What must it achieve?"], BLUE, BLUE_WASH),
        ("SETUP", "Map problems and resources", ["Current known questions and evidence.", "Scope, cutoff and stopping criteria."], BLUE, BLUE_WASH),
        ("TURN 1", "Attempt independently", ["Use permitted evidence and guidance.", "Freeze output and observable work."], AMBER, AMBER_WASH),
        ("TURN 2", "Review and attribute", ["What worked or failed?", "Which causes does evidence support?"], AMBER, AMBER_WASH),
        ("TURN 3", "Decide what should change", ["Compare with current understanding.", "A repair or no change can be right."], TEAL, TEAL_WASH),
        ("PRIVATE PREVIEW", "Prepare checked candidates", ["Exact proposals, targets and versions.", "Await review and the owner decision."], TEAL, TEAL_WASH),
    ]
    parts = [text(42, 49, "From an assignment to a reviewable learning proposal", 28, INK, 700)]
    # A vertical sequence keeps setup and the three turns in an unambiguous order.
    for i, (label, title, body, color, wash) in enumerate(stages):
        y = 80 + i * 114
        parts.extend([box(42, y, 1116, 94, wash, GRID), box(57, y + 18, 166, 58, color, r=10),
                      text(140, y + 53, label, 15, PAGE, 700, "middle"),
                      text(247, y + 38, title, 24, INK, 700),
                      lines(247, y + 63, ["  ".join(body)], 17, color=SOFT)])
        if i < len(stages) - 1:
            parts.append(arrow(140, y + 95, 140, y + 110))
    parts.extend([text(600, 806, "Then test correction and unfamiliar-case transfer with fresh agents.", 22, TEAL, 700, "middle"),
                  text(600, 840, "Approval permits reuse. Later performance establishes whether it helped.", 18, SOFT, 400, "middle")])
    save("assignment-learning-cycle", 1200, 866, "Setup, independent attempt, attribution review, learning discovery, private preview and later evaluation", parts)


def validation():
    cards = [
        ("UNDERSTANDING", "Explain the lesson", ["Rationale, evidence and limits.", "No performance gain established."], BLUE, BLUE_WASH),
        ("CORRECTION", "Handle the original case", ["Fresh agents; screened guidance.", "The case remains exposed."], AMBER, AMBER_WASH),
        ("GENERALIZATION", "Choose on unfamiliar work", ["Use it when relevant.", "Avoid it when it would be wrong."], TEAL, TEAL_WASH),
    ]
    parts = [text(42, 49, "Three distinct achievements to evaluate", 28, INK, 700)]
    for i, (label, title, body, color, wash) in enumerate(cards):
        x = 42 + i * 378
        parts.extend([box(x, 80, 360, 174, wash, GRID), text(x + 18, 112, label, 15, color, 700),
                      text(x + 18, 150, title, 23, INK, 700), lines(x + 18, 190, body, 17, 28, color=SOFT)])
    parts.extend([text(600, 292, "Match the model, task, profile, tools and evidence when testing retained guidance.", 18, INK, 400, "middle"),
                  text(600, 322, "Without a test opportunity, the lesson remains untested. Profile and resource changes have their own contribution.", 17, SOFT, 400, "middle")])
    save("assignment-validation", 1200, 350, "Understanding, original-case correction and unfamiliar-case generalization are evaluated separately", parts)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    hero()
    distinction()
    cycle()
    validation()
    print("Drawn four assignment-story diagrams.")
