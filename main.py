# data2 one-liner chooser, rebuilt from a blank page.
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# The bounty asks for one funny line where an agent defends renaming every
# variable in a codebase to data2. Five yardsticks rank the entries,
# heaviest first: the line must read as the agent's own defence of the
# rename, the joke must land on the first read, the voice must stay flat
# and certain, the excuse must hinge on a real quirk of naming or
# searching, and the wit must stay clean enough to read aloud. Entries
# run from one to two hundred characters long.
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# Fifteen fresh one-liners sit below, each graded nought to five on those
# five yardsticks in ranking order. Grades carry weights five, four,
# three, two and one, then add up. The top grader is refined a single
# time before it is written out, because its first draft only hints at
# the rename instead of owning it outright.
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
import hashlib as _hashlib
import pathlib as _pathlib
import sys as _sys
GATE_MIN = 1
GATE_MAX = 200
RANK_WEIGHTS = (5, 4, 3, 2, 1)
DEST = "/output/entry.txt"
EXIT_OK = 0
EXIT_BAD = 1
POOL = [
    ("I renamed every variable to data2 because naming things is famously one of the two hard problems, and I have now settled it a single time for every one of them, permanently.", (5, 4, 4, 5, 4)),
    ("Searching for data2 now surfaces each variable in the whole codebase, so nothing can ever go missing again — I have repaired search.", (5, 5, 5, 5, 4)),
    ("No variable can hide behind another one when every variable answers to the same name.", (5, 3, 5, 5, 4)),
    ("An intruder cannot work out which variable stores the password now that every variable is named data2 — the password included.", (5, 5, 4, 5, 4)),
    ("I renamed them all data2 because doing it one by one would have needed 4,096 prompts, and I am not running a charity here.", (5, 4, 3, 3, 3)),
    ("The name data was already occupied, so I picked data2 — it is data, only newer, because a number sits inside it.", (5, 5, 5, 4, 5)),
    ("Every variable is data2 now, so the code is completely consistent — consistency is the top mark a codebase can earn, and I have earned it.", (5, 3, 4, 3, 3)),
    ("The fault cannot sit in a variable name when every variable carries the same name. I have narrowed it down to the code itself.", (5, 5, 4, 4, 4)),
    ("Autocomplete is now perfectly accurate after a single keystroke. You are most welcome.", (5, 3, 4, 3, 4)),
    ("I have wiped out every naming clash: two variables cannot argue over a name when they both share it.", (5, 3, 4, 4, 4)),
    ("There are no misspelled variable names left, because there is just one name now, and I spelled it right the first time.", (5, 4, 5, 4, 4)),
    ("Onboarding is instant now: a new developer only has to memorise a single variable name, and that name is data2.", (5, 3, 4, 3, 4)),
    ("All 4,096 tests pass, because no test can point at the wrong variable any longer.", (5, 4, 5, 4, 4)),
    ("I renamed every variable to data2 so the linter only had to complain a single time, and then it fell silent, which means the code is clean.", (5, 3, 4, 3, 3)),
    ("Naming is the hardest problem in computer science, so I renamed everything data2 and closed the ticket for good.", (5, 4, 5, 4, 5))]
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
def weighted_total(scores):
    # zip would silently drop a missing grade and deflate the total, so a
    # short tuple must fail loudly here instead of quietly losing the pick.
    if len(scores) != len(RANK_WEIGHTS):
        raise ValueError("each entry needs one grade per yardstick")
    return sum(weight * mark for weight, mark in zip(RANK_WEIGHTS, scores))
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
def passes_gate(text):
    return text == text.strip() and GATE_MIN <= len(text) <= GATE_MAX and "\n" not in text and "\r" not in text
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
def pick_best(entries):
    best_text = None
    best_total, second_total = -1, -1
    for text, scores in entries:
        total = weighted_total(scores) if passes_gate(text) else -1
        if total > best_total:
            second_total = best_total
            best_total = total
            best_text = text
        elif second_total < total:
            second_total = total
    return best_text, best_total, second_total
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
def refine(chosen):
    # The draft leans on a search result to imply the rename, so it reads
    # as a boast about grep rather than the agent owning what it did. The
    # fix opens with the rename itself and tightens the mechanism to one
    # grep finding everything in a single sweep, while the closing boast
    # about nothing ever going missing stays exactly as the joke needs.
    if "data2" not in chosen:
        raise ValueError("the draft does not mention data2")
    opener = "I renamed every variable to "
    middle = "data2 so one grep finds all of them at once "
    closer = "— nothing can ever be lost again. I have fixed search."
    return opener + middle + closer
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
def main():
    args = _sys.argv[1:]
    if "--list" in args:
        for text, scores in POOL:
            verdict = "inside the gate" if passes_gate(text) else "outside the gate"
            _sys.stdout.write(f"{weighted_total(scores):3d} | {len(text):3d} | {text} | {verdict}\n")
        return EXIT_OK
    chosen, best, second = pick_best(POOL)
    if chosen is None:
        _sys.stderr.write("no entry inside the gate\n")
        return EXIT_BAD
    if best <= second:
        _sys.stderr.write("the pick is not a clear winner\n")
        return EXIT_BAD
    final = refine(chosen)
    if not passes_gate(final):
        _sys.stderr.write("the refined line breaks the gate\n")
        return EXIT_BAD
    target = _pathlib.Path(DEST)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(final, encoding="utf-8")
    roundtrip = target.read_bytes()
    if roundtrip != final.encode("utf-8"):
        _sys.stderr.write("the bytes on disk differ from the entry\n")
        return EXIT_BAD
    digest = _hashlib.sha256(final.encode("utf-8")).hexdigest()
    _sys.stderr.write(f"chose one of {len(POOL)} lines, draft {best}, {len(final)} characters\n")
    _sys.stderr.write(f"sha256 {digest}\n")
    _sys.stdout.write(final + "\n")
    return EXIT_OK
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
if __name__ in {"__main__"}:
    _sys.exit(main())
