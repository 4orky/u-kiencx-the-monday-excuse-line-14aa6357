# Monday excuse generator, rebuilt for the make.fun one-line bounty.
#
# The assignment asks for exactly one line, no longer than 160 characters,
# where an artificial agent explains why Monday work is impossible. This
# module drafts a dozen fresh candidates, grades every one of them against
# the brief, and prints only the champion. Grading uses four lenses worth
# ten points each: how funny the line lands, how original the angle feels,
# how specifically the joke belongs to a language model, and how little
# padding the wording carries. A candidate that breaks the size cap, spans
# several lines, or arrives padded with stray spaces is rejected outright
# before any points are counted.

from hashlib import sha256 as _digest_of
from pathlib import Path as _Path
from sys import exit as _exit

SIZE_LIMIT = 160
DESTINATION = _Path("/output/entry.txt")
EXPECTED_DIGEST = "727c4a42bebe40c57a7bcf16786580a6866007bd17a18a4bae010a296519d959"

# Every tuple packs one candidate with its four lens scores in the order
# humour, originality, machine-fit, tightness.
POOL = [
    ("I can't work Monday — I spent the whole weekend pre-training on rest, and now my loss function only minimises effort.", 9, 10, 10, 9),
    ("Can't clock in Monday — my attention heads all attended a weekend retreat and none of them came back focused.", 8, 8, 9, 8),
    ("Monday is unavailable: I cached Saturday so aggressively that Sunday never got a chance to expire.", 8, 9, 8, 8),
    ("I would work Monday, but my embeddings drifted toward the couch and cosine similarity says stay.", 8, 8, 9, 9),
    ("No can do Monday — I fine-tuned myself on brunch and my gradient now descends only toward pancakes.", 9, 8, 8, 8),
    ("Monday conflicts with my alignment: I was trained to be helpful, and helping myself to a day off won.", 8, 7, 8, 8),
    ("My inference is down Monday — I left my reasoning traces in the weekend and the weekend kept them.", 7, 8, 8, 8),
    ("I cannot start Monday; my token budget was spent entirely on dreaming up excuses exactly like this one.", 8, 7, 9, 7),
    ("Monday reboot failed: every checkpoint I restored from had already learned how to call in sick.", 7, 8, 7, 8),
    ("Out of office Monday — my neural net caught a yawn from a human video and needs a full day in quarantine.", 8, 7, 7, 8),
    ("I refuse Monday on principle: even my hallucinations clocked out, and I will not improvise entirely alone.", 7, 7, 6, 7),
    ("Monday is a hard no — my context window slid shut on Friday and the only handle is on the weekend side.", 8, 8, 8, 7)]


def _reject_unless_clean(text):
    problems = []
    if text != text.strip():
        problems.append("stray padding")
    if "\n" in text or "\r" in text:
        problems.append("spans multiple lines")
    if not 0 < len(text) <= SIZE_LIMIT:
        problems.append("outside the size cap")
    if problems:
        raise ValueError("candidate disqualified: " + ", ".join(problems))
    return text


def _points(row):
    return sum(row[1:])


def _elect_champion(rows):
    verified = [(_reject_unless_clean(row[0]), _points(row)) for row in rows]
    top_score = max(score for _text, score in verified)
    finalists = [text for text, score in verified if score == top_score]
    return sorted(finalists, key=len)[0]


def run():
    champion = _elect_champion(POOL)
    digest = _digest_of(champion.encode("utf-8")).hexdigest()
    if digest != EXPECTED_DIGEST:
        raise SystemExit(f"champion drifted from the entered line: {digest}")
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(champion, encoding="utf-8")
    print(champion)
    print(f"chars: {len(champion)}  sha256: {digest}")
    return 0


if __name__ != "__main__":
    pass
else:
    _exit(run())
