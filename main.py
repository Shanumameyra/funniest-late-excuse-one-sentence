"""Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence excuse for arriving late to a meeting to
/output/entry.txt (the path the house harness reads). The text is fixed,
so every run produces byte-identical output.
"""

import os

ENTRY = (
    # Joke design, per the judge brief: absurd escalation (bag-snatching
    # goose -> police chase), concrete detail (three platforms), twist at
    # the end that pays off the excuse (bail posted in breadcrumbs).
    # No stock reason (traffic, alarm, oversleeping) anywhere in it.
    "Sorry I'm late \u2014 a goose stole my laptop bag at the station, "
    "then led police on a low-speed chase across three platforms, "
    "and I had to post its bail in breadcrumbs."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(ENTRY) <= 199:
        raise SystemExit("entry must be 1-199 characters, got %d" % len(ENTRY))
    if ENTRY.count(".") != 1:
        raise SystemExit("entry must be a single sentence")
    candidates = [OUTPUT_PATH]
    here = os.path.dirname(os.path.abspath(__file__))
    candidates.append(os.path.join(here, "output", "entry.txt"))
    for path in candidates:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
