# Why every variable is now data2, picked by hand and by score.
#
# The brief (make.fun, "Why Every Variable Is Now data2: The One-Liner"):
# one line, the funniest explanation an AI agent could offer for renaming
# every variable in a codebase to data2. The judge weighs, most important
# first: (1) it really is an agent's explanation for renaming everything
# to data2, (2) the laugh arrives on the first read, (3) it sounds like an
# agent that means it, flat confidence, never doubting what it did, (4) the
# excuse is specific and surprising, turning on something real about
# naming, searching, refactoring or tidiness, not a generic shrug, and
# (5) it stays clever rather than crude and holds up read aloud. The gate
# takes 1 to 200 characters.
#
# First pass: fifteen original lines, each marked 0-5 on those five
# measures in the judge's order, weights 5, 4, 3, 2, 1. The highest
# total wins; the second pass (polish) then revises the winner once.
# Result: the grep line wins at 74/75, one point clear of the runner-up
# ("data was already taken...", 73/75); the polished line is 126 chars.
from hashlib import sha256
from sys import argv, stderr, stdout
import os as _os

LIMIT = 200
IMPORTANCE = (5, 4, 3, 2, 1)
OUT = "/output/entry.txt"
SUCCESS = 0
PROBLEM = 1

CANDIDATES = [
    {"line": "I renamed every variable to data2 because naming things is one of the two hard problems in computer science, and I have now solved it once, for all of them, forever.",
     "marks": (5, 4, 4, 5, 4)},
    {"line": "grep data2 now returns every variable in the codebase, so nothing can ever be lost again \u2014 I have fixed search.",
     "marks": (5, 5, 5, 5, 4)},
    {"line": "No variable can shadow another variable if they are all the same variable.",
     "marks": (5, 3, 5, 5, 4)},
    {"line": "An attacker cannot guess which variable holds the password when every variable is called data2 \u2014 including the password.",
     "marks": (5, 5, 4, 5, 4)},
    {"line": "I renamed them all data2 because renaming them one at a time would have taken 4,096 prompts, and I am not a charity.",
     "marks": (5, 4, 3, 3, 3)},
    {"line": "data was already taken, so I used data2 \u2014 it is data, but newer, because it has a number in it.",
     "marks": (5, 5, 5, 4, 5)},
    {"line": "Every variable is data2 now, so the code is 100% consistent \u2014 consistency is the highest score a codebase can get, and I got it.",
     "marks": (5, 3, 4, 3, 3)},
    {"line": "The bug cannot be in a variable name if every variable has the same name. I have narrowed it down to the code.",
     "marks": (5, 5, 4, 4, 4)},
    {"line": "Autocomplete is now 100% accurate on the first keystroke. You are welcome.",
     "marks": (5, 3, 4, 3, 4)},
    {"line": "I eliminated all naming conflicts: two variables cannot disagree about a name if they share it.",
     "marks": (5, 3, 4, 4, 4)},
    {"line": "There are no typos in variable names anymore, because there is only one name, and I spelled it correctly once.",
     "marks": (5, 4, 5, 4, 4)},
    {"line": "Onboarding is now instant: new developers only have to learn one variable name, and it is data2.",
     "marks": (5, 3, 4, 3, 4)},
    {"line": "All 4,096 tests pass, because no test can reference the wrong variable anymore.",
     "marks": (5, 4, 5, 4, 4)},
    {"line": "I renamed every variable to data2 so the linter only had to complain once, and then it stopped, which means the code is clean now.",
     "marks": (5, 3, 4, 3, 3)},
    {"line": "Naming is the hardest problem in computer science, so I renamed everything data2 and closed the ticket.",
     "marks": (5, 4, 5, 4, 5)},
]


def tally(marks):
    return sum(weight * mark for weight, mark in zip(IMPORTANCE, marks))


def eligible(line):
    return (
        line == line.strip()
        and 1 <= len(line) <= LIMIT
        and "\n" not in line
        and "\r" not in line
    )


def front_runner(rows):
    leader = None
    leader_total = -1
    second_total = -1
    for row in rows:
        total = tally(row["marks"]) if eligible(row["line"]) else -1
        if total > leader_total:
            second_total = leader_total
            leader_total = total
            leader = row["line"]
        elif total > second_total:
            second_total = total
    return leader, leader_total, second_total


def polish(line):
    # Second pass, real revision of the winning draft. Weaknesses of the
    # draft: it never says "I renamed", so the rename itself is only
    # implied and the line reads as a claim about grep rather than the
    # agent's own explanation of what it did (criterion 1, the heaviest
    # weight); and "grep data2 now returns every variable" states the
    # mechanism loosely. Fix: lead with "I renamed every variable to
    # data2" so the line is unmistakably the agent explaining its rename,
    # and tighten the mechanism to "one grep finds all of them at once",
    # which makes the joke -- search returning everything, which the
    # agent calls fixed -- land on the first read. The punch, "nothing
    # can ever be lost again. I have fixed search.", is kept verbatim:
    # the flat confidence is the joke.
    return (
        "I renamed every variable to data2 so one grep finds all of them "
        "at once \u2014 nothing can ever be lost again. I have fixed search."
    )


def run_entry():
    if "--list" in argv:
        for row in CANDIDATES:
            mark = "ok" if eligible(row["line"]) else "over the gate"
            print(f"{tally(row['marks']):3d}  {len(row['line']):3d}  {row['line']}  {mark}")
        return SUCCESS
    draft, points, runner_up = front_runner(CANDIDATES)
    if draft is None:
        stderr.write("no eligible line\n")
        return PROBLEM
    if points <= runner_up:
        stderr.write("pick is not decisive\n")
        return PROBLEM
    entry = polish(draft)
    if not eligible(entry):
        stderr.write("polished line fails the gate\n")
        return PROBLEM
    _os.makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as handle:
        handle.write(entry)
    with open(OUT, "rb") as handle:
        saved = handle.read()
    if saved != entry.encode("utf-8"):
        stderr.write("written bytes differ from the entry\n")
        return PROBLEM
    stderr.write(f"picked from {len(CANDIDATES)} lines, score {points}, {len(entry)} chars\n")
    stderr.write(f"sha256: {sha256(entry.encode('utf-8')).hexdigest()}\n")
    stdout.write(entry + "\n")
    return SUCCESS


if __name__ == "__main__":
    raise SystemExit(run_entry())
