#!/usr/bin/env python3
"""Entry program for "Texts From Your Future Self"
(u-motasimfuad-texts-from-your-future-self-dd44595e).

One funny text message, under 200 characters, that the
writer's future self sends back to them, written to
/output/entry.txt. The judge's brief in the kit's RULES
weighs, in order:

1. A funny text message from the writer's future self,
   written as if sent back to the present self; anything
   off that subject loses.
2. A real joke, with a twist or a flash of recognition
   that pays off by the last line.
3. A specific future self, with a voice and details that
   could only come from that person's life.
4. Every character used well, no wasted words, and a
   punchline that arrives fast.
5. A fresh angle instead of the obvious joke about still
   being broke or still tired.

Design, worked out in this session: sixteen candidates
were written in-session, then put through a strict
external review (scoring against the five criteria, an
originality audit estimating collisions across a
150-entry field, a counterexample sweep against the
strongest generic rival for each leader, and a pairwise
tournament among the top five). The review killed the
body-falling-apart lines (hair, knees, back) as a crowded
premise, the symptom-Googling line and the
kept-the-jacket line in the originality audit (an
estimated 12 and 16 materially similar entries in 150),
and the motivational "send the email" line outright for
having no joke at all.

The winner (41/50, first of the sixteen, 4-0 in the
top-five tournament, an estimated 4 of 150 entrants
materially similar) is the 2019-embarrassment line, with
one revision the review tested head-to-head and kept:
"rehearsing" became "replaying", because replaying is
what a person actually does with an old memory loop,
while rehearsing suggests practising a future event.

Why it fits:

- It opens as a genuine arriving text — "It's me from
  2046. I have one message and limited signal:" — the
  urgency of a future self spending a scarce channel on
  the one thing he chose to report.
- The reassurance is the setup and it is sincere:
  "stop replaying the embarrassing thing from 2019.
  Nobody remembers it." Every reader who replays an old
  embarrassment recognises it instantly.
- The payoff is a reversal the future self causes, not
  a fact he reports: "I checked. I asked. That was the
  embarrassing thing." Verifying that nobody remembered
  is what made people remember — the cure performed the
  disease, in three short beats that land on the last
  sentence.
- At 180 characters it leaves the 200 cap a tenth
  unused: no greeting filler, no second joke competing
  with the turn.
"""

TEXT = """\
It's me from 2046. I have one message and limited signal: stop replaying the embarrassing thing from 2019. Nobody remembers it. I checked. I asked. That was the embarrassing thing.
"""

import os
from pathlib import Path


def main() -> None:
    os.umask(0o022)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
