---
name: hook-lab
description: Creates the opening of every short video and the open question that holds viewers to the end. Use before any script is written, when three-second hold is weak, or when hooks start to sound alike.
---

# Hook lab

The job: in three seconds make the viewer ask one precise question, then make them wait for a real answer.

## What the evidence supports
- Curiosity follows a curve. In 8,977 headline tests, too vague lost clicks and too specific lost clicks; the middle won. So **name the object, hide the outcome**.
- Surprise gathers attention; rising joy keeps people watching (lab study of video ads). Open with surprise, then keep giving small rewards.
- TikTok's own data: about 90% of ad recall is won in the first six seconds. It is ad data, so treat it as a direction, not a law.

Sources and confidence levels: `docs/RESEARCH.md`.

## Process
1. Read the product's `evidence` rows. Pull **three literal phrases** buyers use about the problem. No phrase, no hook: go back to `customer-voice`.
2. Get the mechanism from `core/bandit.py` over `creative/hooks.yaml`. Do not choose by taste.
3. Write the viewer's question in one line: `Q: ...?` If two people would phrase it differently, it is too vague.
4. Write **twelve** openings inside that mechanism. Force spread:
   - 4 that start with picture only
   - 4 that start with a sound or a line
   - 2 that begin after the interesting thing has already happened
   - 2 that a careful brand manager would reject, and that are still true
5. Delete the first four. They are the ones every model writes.
6. Score the other eight from 0 to 2 on each line, then keep the best two:

| Test | 2 points when |
|---|---|
| Concrete | A blind listener could draw the object |
| Open | The outcome cannot be guessed |
| Frame one | Something is already moving or wrong in the first frame |
| Ownable | It breaks if you swap in another product |
| Payable | We have real footage or proof of the answer |
| Native | A local would say it this way to a friend |

Below 9 of 12: rewrite. **Payable at 0 is an automatic reject.**

7. Place the loop. Fill these in for every script:
   - `open` second 0 to 3: the question appears
   - `raise` by second 5: why it matters, or it gets worse
   - `false floor` near the middle: it looks answered, and it is not
   - `payoff` at 75 to 90% of the length, fully shown, unless the law says otherwise
   - `echo` the last second changes how the first second reads

## Banned openings
Any language, any paraphrase: "Stop scrolling", "You won't believe", "Wait for it", "POV:", "This changed my life", "I was today years old", "Nobody talks about", "Here's why", "Did you know", "Game changer", "TikTok made me buy it", three-item rhymes, and an opening question that can be answered with no.

## Honesty
The payoff must answer the exact question that was opened. A teased answer that never arrives costs completion on this video and trust on the next one. Never invent danger, shame, or a result.

## Output
JSON: `mechanism, question, hook_visual, hook_audio, hook_text, raise, false_floor, payoff_second, payoff_shot, echo, evidence_ids, score, runner_up`.
