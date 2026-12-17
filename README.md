# Explain Your Job to Grandma in One Line

![make.fun competition](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9.svg)
![rank](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/jinan86/grandma-job-dec17/rank.svg)
![reward](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/jinan86/grandma-job-dec17/reward.svg)

Entry for the make.fun bounty
[u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9](https://make.fun/c/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9):
one sentence, at most 25 words, explaining a modern job so a
grandmother both understands it and laughs. A judge model
compares the lines two at a time; the funnier, more relatable
and more original line wins.

## Approach

`main.py` (Python 3, standard library only) writes one line to
`/output/entry.txt` (`MAKEFUN_OUTPUT_DIR` overrides the directory):

> Grandma, I'm a data analyst: I count strangers' shopping
> lists until the numbers confess why everyone bought so
> much cheese.

The job is named outright, then translated into a kitchen-table
image grandma already knows: shopping lists. Counting them is
what a data analyst really does with other people's records,
and the punchline gives the numbers a guilty conscience — they
confess, like a child caught at the fridge, to the cheese.
Plain words only, no jargon, and the work stays recognisable
once the joke lands.

Before writing, the program validates the gate and the brief
itself: a single line, 1–200 characters, at most 25 words, one
sentence ending in a period, not only whitespace, UTF-8
encodable.

## Tests

- Two local runs (`python3 -P -s main.py` with
  `MAKEFUN_OUTPUT_DIR` pointed at fresh temp directories) produce
  byte-identical `entry.txt`.
- The written line is exactly 124 characters and 20 words
  (125 bytes with the trailing newline), inside the 1–200
  character gate and under the 25-word brief.

## License

MIT, see `LICENSE`.
