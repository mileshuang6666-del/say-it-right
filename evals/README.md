# Simulated test

Run on 2026-12-22 with Claude Opus 5.6. 100 requests, each answered with and without the skill. Everything was played by AI. All texts are in Traditional Chinese and are fictional.

## Results

| Per request, out of 8 checks | With | Without |
|---|---|---|
| Met | 4.25 | 3.28 |
| Contradicted | 1.09 | 1.83 |

Difference in checks met: 0.97 (95% interval 0.65 to 1.29). With the skill did better on 57 requests, the same on 26, worse on 17.

Two of the 8 checks settle a phrase that can be read two ways. Right: 86% with, 60% without. Wrong: 7% with, 28% without.

Run `python3 evals/score.py` to recompute these from [results.json](results.json).

## Method

1. A script drew 100 kinds of work and subjects at random.
2. An AI that was told nothing about the test wrote, for each, a vague first message, the picture in that person's head, and 8 yes/no checks.
3. The same model answered each message with the skill and without it. It could ask or start right away.
4. Another AI played the person. It answered only what was asked, without volunteering anything else.
5. Each side described what it would make, in at most 200 characters.
6. Two AI judges marked the descriptions against the checks without knowing which side wrote them. On 30 descriptions marked by both, they agreed on 90% of checks.

## Limits

- No real people, and no finished work was built or compared.
- Requests were processed in batches of 50, not as 100 separate chats.
- The skill asked every time. Without it, the AI asked in 37 of 100. On those 37 the gain was smaller: 0.59 (95% interval 0.07 to 1.11).
- The test cannot tell how much of the gain comes from naming the technique and how much from simply asking first.
- Web pages (12 requests) showed no clear gain: 3.83 with, 3.75 without. Product videos were close too. Groups this small are only a hint.
- The people had to read a confirmation of about 350 characters.
- The AIs ran in a workspace that held some background on this project. They were told to ignore it, but it was not a clean room.
- The author of the skill ran this test.
