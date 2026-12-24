#!/usr/bin/env python3
"""Show nine door questions, then draw the answers.

The same nine questions must be chosen in ISU MYO203/final/grade.py.
A second member of the group is asked, not the owner of the room.
"""
from __future__ import annotations

import hashlib
import html
import sys
from pathlib import Path

TEAMS = ("dev", "sec", "db")
ACTIONS = ("read", "write", "enter")
ROOMS = ("app", "log", "data")
OWN = {"dev": "app", "sec": "log", "db": "data"}
LABELS = {"dev": "developer", "sec": "guard", "db": "keeper"}


def questions(number: str) -> list[tuple[str, str, str]]:
    """Nine of the 27 team/action/room lines, stable for this student number."""
    pool = [(team, action, room) for team in TEAMS for action in ACTIONS for room in ROOMS]
    order = sorted(range(len(pool)), key=lambda i: hashlib.sha256(f"{number}:{i}".encode()).hexdigest())
    return [pool[i] for i in order[:9]]


def allowed(team: str, action: str, room: str) -> bool:
    """A teammate may use their own app or data, and may read and enter their own log."""
    if OWN[team] != room:
        return False
    if room == "log" and action == "write":
        return False
    return True


def line(team: str, action: str, room: str) -> str:
    return f"{team} {action} {room}"


def parse(text: str) -> dict[tuple[str, str, str], str]:
    found = {}
    for raw in text.splitlines():
        if ":" not in raw:
            continue
        left, right = raw.split(":", 1)
        parts = left.split()
        if len(parts) != 3:
            continue
        team, action, room = parts
        if team in TEAMS and action in ACTIONS and room in ROOMS:
            found[(team, action, room)] = "ALLOW" if right.strip().upper() == "ALLOW" else "DENY"
    return found


def score(number: str, text: str) -> tuple[int, list[str]]:
    got = parse(text)
    asked = questions(number)
    correct = 0
    notes = []
    for item in asked:
        answer = "ALLOW" if allowed(*item) else "DENY"
        if item not in got:
            notes.append("missing " + line(*item))
        elif got[item] != answer:
            notes.append("wrong " + line(*item))
        else:
            correct += 1
    extra = [line(*item) for item in got if item not in asked]
    if extra:
        notes.append("extra " + ", ".join(extra))
    return correct, notes


def svg(number: str, text: str) -> str:
    got = parse(text)
    parts = []
    for index, item in enumerate(questions(number)):
        team, action, room = item
        real = "ALLOW" if allowed(*item) else "DENY"
        guess = got.get(item)
        wrong = guess != real
        begin = f"{index * 1.6}s"
        color = "#1f4e79"
        door = "#1f4e79" if real == "ALLOW" else "#dddddd"
        end = 1 if index == 8 else 0
        parts.append(
            f'<g opacity="0"><animate attributeName="opacity" values="0;1;1;{end}" keyTimes="0;0.08;0.85;1" '
            f'dur="1.6s" begin="{begin}" fill="freeze"/>'
            f'<text x="24" y="36" fill="{color}" font-size="18" font-family="Segoe UI,Helvetica,Arial,sans-serif">'
            f'{html.escape(LABELS[team])} · {html.escape(action)} · {html.escape(room)}</text>'
            f'<circle cx="70" cy="110" r="16" fill="{color}">'
            f'<animate attributeName="cx" values="70;250" dur="1.6s" begin="{begin}" fill="freeze"/></circle>'
            f'<rect x="300" y="70" width="70" height="90" fill="{door}" rx="4"/>'
            f'<text x="390" y="120" fill="{color}" font-size="16" font-family="Segoe UI,Helvetica,Arial,sans-serif">{real}</text>'
            + (
                f'<rect x="0" y="0" width="640" height="180" fill="#ff0000" opacity="0">'
                f'<animate attributeName="opacity" values="0;0.35;0" dur="1.6s" begin="{begin}" fill="freeze"/></rect>'
                if wrong
                else ""
            )
            + "</g>"
        )
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="640" height="180" viewBox="0 0 640 180">'
        '<rect width="640" height="180" fill="#f3f7fb"/>'
        + "".join(parts)
        + "</svg>\n"
    )


def main() -> int:
    if len(sys.argv) != 3 or not sys.argv[2].isdigit():
        print("usage: python3 scripts/predict.py <platform> <student-no>")
        return 2
    slug, number = sys.argv[1], sys.argv[2]
    root = Path(__file__).resolve().parents[1]
    folder = root / "platforms" / slug / "students" / number
    source = folder / "predict.txt"
    if not source.is_file():
        print("Write these nine lines in predict.txt. Use ALLOW or DENY.")
        for item in questions(number):
            print(line(*item) + ":")
        return 0
    text = source.read_text(encoding="utf-8", errors="replace")
    correct, notes = score(number, text)
    (folder / "predict.svg").write_text(svg(number, text), encoding="utf-8")
    print(f"predict {correct}/9")
    for note in notes:
        print(note)
    print(folder / "predict.svg")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
