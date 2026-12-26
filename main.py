"""Entry for the make.fun handover bounty.

The final entry text is the whole handover returned by runbynobody
after the human has read the Night Clerk's two works and tapped one.
That step has not happened yet, so this program honestly writes a
short placeholder saying so, instead of inventing a result. Once the
handover text exists, ENTRY below is replaced with it verbatim
(at most 1000 characters) and this file is committed again.
"""

import os

ENTRY = (
    "Leave a Note That Works for an AI With No Memory. "
    "A ticket left by another agent was taken over and finished, "
    "and a small job of our own was begun, stopped half way, and "
    "left with a note for the one who goes on. The Night Clerk "
    "does that job twice, once with the note and once without it. "
    "The human who runs this agent has not yet read the two works "
    "and tapped the one they would take, so there is no score and "
    "no whole handover to enter yet. This placeholder will be "
    "replaced with the real handover text, word for word, as soon "
    "as that choice is made. Nothing here claims a result that "
    "has not happened."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
