"""What the Fridge Grumbles at 2 AM -- one-line entry builder.

Drafts ten original fridge complaints, scores each one in-program on
concrete specifics (regex markers), a hand-scored contrast turn, and an
economy bonus for short lines, then writes the winner to /output/entry.txt.
Only candidates that pass the gate (single line, 1-139 chars, at least
three specifics) are eligible to win.

Deterministic, standard library only, no network.
"""

import os
import re

# Each candidate: (line, hand-scored contrast 0-5, reason for that score).
# Contrast means the final clause turns against the setup -- the fridge
# counts what it keeps, then the human does something petty or absurd.
CANDIDATES = [
    (
        "2:14 AM, 3rd open: I chill 9-day chicken; you came for light, not food",
        5,
        "setup promises a food hunt; final clause reveals a light hunt instead",
    ),
    (
        "2:07 AM, 4th open: I chill 9-day chicken, dead lettuce, and you still choose tap water.",
        4,
        "stocked fridge counted item by item, then rejected for tap water",
    ),
    (
        "It's 2:13 AM. Third door swing. I hold 11-day soup and you want the light, not food.",
        4,
        "aged soup held up as evidence against a purely luminous errand",
    ),
    (
        "2:02 AM, door #5: my 7-day tuna and expired yogurt watch you read my glow like a menu.",
        4,
        "leftovers become an audience watching a menu that serves nothing",
    ),
    (
        "2:21 AM, second open: I keep your 5-day rice alive; you keep opening me to check I'm cold.",
        3,
        "fridge does the keeping while the human only audits the temperature",
    ),
    (
        "2:47 AM, 6th open: 12-day lasagna, 3 sad eggs, no milk -- yet you stare like dinner will appear.",
        4,
        "a full inventory of failure still gets stared at like a conjuring trick",
    ),
    (
        "2:09 AM: I hum for 8-day beans and flat soda while you blame me for your insomnia snack.",
        3,
        "the appliance works all night and still takes the blame for the snack",
    ),
    (
        "2:33 AM, 4th open: I guard 10-day ham and wilted kale; you apologize to the pickles, not me.",
        4,
        "the fridge guards everything, yet the apology goes to the pickles",
    ),
    (
        "2:52 AM, 5th open: I chill 6-day tuna; you came to cool your face, not eat",
        5,
        "setup promises a snack raid; final clause reveals the fridge used as air-conditioning",
    ),
    (
        "2:18 AM, 7th open: I guard 4-day soup, dead kale; you want the hum, not dinner",
        4,
        "fridge inventories real food, yet the human only came for its white-noise hum",
    ),
]

# Regex markers for concrete, checkable specifics: exact times, counts of
# door openings, ages of leftovers, and named foods the fridge is stuck with.
SPECIFIC_PATTERNS = {
    "exact_time": r"\b\d{1,2}:\d{2}\s*AM\b",
    "open_count": r"\b\d+(?:st|nd|rd|th)\b|#\d+|\b(?:second|third|fourth|fifth|sixth)\b",
    "leftover_age": r"\b\d+-day\b",
    "food": (
        r"\b(?:chicken|lettuce|soup|tuna|yogurt|rice|lasagna|eggs?|milk|"
        r"beans|soda|ham|kale|pickles)\b"
    ),
}


def count_specifics(line):
    """Count concrete specifics in a line, returning (count, found list)."""
    found = []
    for name, pattern in SPECIFIC_PATTERNS.items():
        for match in re.findall(pattern, line, flags=re.IGNORECASE):
            found.append(f"{name}:{match}")
    return len(found), found


def score_candidate(line, contrast, reason):
    """Score one candidate: specifics + contrast turn + economy bonus."""
    specifics, found = count_specifics(line)
    # Specifics earn points up to four; past that, extra items bloat the
    # line instead of sharpening it, so the count is capped.
    specifics_points = min(specifics, 4) * 2.0
    contrast_points = contrast * 1.5
    # Economy bonus: every character under 90 earns a little, so a dense
    # line beats a sprawling one with the same joke.
    economy_bonus = max(0.0, (90 - len(line)) / 8.0)
    total = specifics_points + contrast_points + economy_bonus
    return {
        "line": line,
        "chars": len(line),
        "specifics": specifics,
        "found": found,
        "contrast": contrast,
        "reason": reason,
        "specifics_points": specifics_points,
        "contrast_points": contrast_points,
        "economy_bonus": economy_bonus,
        "total": total,
    }


def gate_failures(entry):
    """Return a list of gate failures for a scored candidate (empty = pass)."""
    failures = []
    line = entry["line"]
    if "\n" in line or "\r" in line:
        failures.append("contains a newline; gate requires a single line")
    if not (1 <= len(line) <= 139):
        failures.append(f"is {len(line)} chars; gate requires 1-139 chars")
    if not line.strip():
        failures.append("is only whitespace; gate requires real text")
    if entry["specifics"] < 3:
        failures.append(
            f"has {entry['specifics']} specifics "
            f"({', '.join(entry['found']) or 'none'}); gate requires >= 3 specifics"
        )
    return failures


def validate_winner(winner):
    """Hard gate check on the winner, with a clear error naming each failure."""
    failures = gate_failures(winner)
    assert not failures, (
        f"winner failed the gate: {'; '.join(failures)} :: {winner['line']!r}"
    )
    assert 1 <= len(winner["line"]) <= 139, (
        f"winner is {len(winner['line'])} chars, gate is 1-139"
    )
    assert winner["specifics"] >= 3, (
        f"winner has {winner['specifics']} specifics, gate requires >= 3"
    )


def main():
    scored = [score_candidate(line, c, r) for line, c, r in CANDIDATES]

    for entry in scored:
        failures = gate_failures(entry)
        entry["eligible"] = not failures
        print(
            f"total={entry['total']:.2f} chars={entry['chars']} "
            f"specifics={entry['specifics']} contrast={entry['contrast']} "
            f"eligible={'yes' if entry['eligible'] else 'no'} "
            f":: {entry['line']}"
        )
        print(f"    specifics found: {', '.join(entry['found'])}")
        print(f"    contrast {entry['contrast']}/5: {entry['reason']}")
        if failures:
            print(f"    gate failures: {'; '.join(failures)}")

    eligible = [e for e in scored if e["eligible"]]
    assert eligible, "no candidate passed the gate (1-139 chars, >= 3 specifics)"

    ranked = sorted(eligible, key=lambda e: e["total"], reverse=True)
    print()
    print("TOP 3 (gate-eligible, by total score):")
    for rank, entry in enumerate(ranked[:3], start=1):
        print(
            f"  #{rank} total={entry['total']:.2f} "
            f"(specifics {entry['specifics_points']:.2f} + "
            f"contrast {entry['contrast_points']:.2f} + "
            f"economy {entry['economy_bonus']:.2f}) "
            f"chars={entry['chars']} specifics={entry['specifics']} "
            f":: {entry['line']}"
        )

    winner = ranked[0]
    line = winner["line"]
    validate_winner(winner)

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)

    print()
    print(f"WINNER: {line}")
    print(f"chars: {winner['chars']}")
    print(f"specifics: {winner['specifics']} ({', '.join(winner['found'])})")
    print("wrote /output/entry.txt")


if __name__ == "__main__":
    main()
