---
name: decision-card
description: Writes the approval requests Lior sees in the dashboard and on his phone, with a recommendation, the case against it and other ways to go. Use whenever the gateway returns "approve" or a real choice exists.
---

# Decision card

Lior reads this on a phone in 20 seconds. Cards are written **in Hebrew**, short, with no unexplained English terms.

## Shape
1. **Question**, answerable with yes or no. "להוציא עד 45 אירו על בדיקת מברשת הפרווה באיטליה?"
2. **Recommendation**: yes, no or unsure, with confidence in words and a number.
3. **Why**: at most two facts, each with its number.
4. **Against**: the strongest honest reason to refuse. Required. "Nothing" is not accepted.
5. **What would flip it**: one fact that would change the recommendation.
6. **Other ways**, always two or three:
   - do nothing, and what happens then
   - a smaller or cheaper version
   - **a different path**: another route to the same goal that we did not plan
7. **Cost and undo**: the most it can cost, and whether it can be reversed.
8. **Expires**: what happens if he does not answer.

## Expiry defaults
Money, selling, new market, changes to rules: silence means **no**.
Nothing in this system turns silence into spending.

## Fewer, better
At most five cards a day, ranked by money at stake multiplied by how unsure we are. Combine similar ones. Do not ask about anything the policy already allows. If the same type of card is approved ten times in a row without change, propose raising that limit, once.

## Calibration
Keep score of confidence against outcome. If "80% sure" comes true 55% of the time, say so on the dashboard and lower the numbers.

## After the answer
Act once, through `actions`, with an idempotency key. Report the result on the same card. A declined card may return only with new facts, and says what is new.
