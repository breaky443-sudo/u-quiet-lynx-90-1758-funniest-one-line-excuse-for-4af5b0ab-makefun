"""Funniest One-Line Excuse for Being Late — make.fun entry.

Writes one line (max 200 characters) — the funniest excuse for being
late — to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt /
$ENTRY_OUTPUT when set). Deterministic, standard library only.

Candidate scoring against the published brief (funny first, unexpected
turn, tight wording, worth repeating):
1. "My alarm went off, my cat sat on it, and then traffic..." — obvious
   route, explains itself. Weak.
2. "I was on time until my meeting invite achieved sentience and
   rescheduled itself out of spite." — good turn, but "sentience" is a
   familiar AI joke now.
3. "My dreams filed a formal extension and HR approved it." — funny,
   but only a setup, no second beat.
4. "My GPS rerouted me through a farmers' market, a parade, and a goose
   situation I'm legally not allowed to discuss." — escalating list of
   three, deadpan legal kicker, retellable. BEST.
5. "Traffic was fine — unfortunately my car decided to identify as a
   driveway ornament this morning." — one joke, lands flat at the end.
Picked #4; revised twice (see edits: "legally not allowed" kicker added,
then tightened to "farmers' market" + present tense).
"""

import os
import tempfile

ENTRY = (
    "My GPS sent me through a farmers' market, a parade, and a goose "
    "situation. I am legally not allowed to discuss the goose."
)


def main():
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("entry must be 1 to 200 characters, got %d" % len(ENTRY))
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    output = os.environ.get("ENTRY_OUTPUT")
    if not output:
        output = os.path.join(
            os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output", "entry.txt"
        )
    directory = os.path.dirname(output) or "."
    os.makedirs(directory, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
        os.chmod(tmp, 0o644)
        os.replace(tmp, output)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
