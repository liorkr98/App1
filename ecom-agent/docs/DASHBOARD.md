# Dashboard specification

Local web app, `http://localhost:8787`, Hebrew, right to left. One user. Working reference with demo data: `dashboard/prototype.html`.

## Screens
Three, reached from the top of the page. Nothing else in the navigation except **Stop**.

### 1. היום (Today)
1. **The sentence.** Money, then change, then attention. Example: "החודש נשארו 412 ₪ אחרי כל ההוצאות. אתמול חנות החיות הרוויחה, הניקיון הפסיד." Each number opens its source.
2. **Decisions.** One card open, the others as single lines. Recommended yes, recommended no and unsure look different before reading.
3. **This week's plan.** The marketer's limit in one sentence, the three moves with their range in euro and minutes, what was left out, and the critic's best objection.
4. **What the agent did alone**, as a short list with undo where undo exists.

### 2. נתונים (Data)
One question at a time, chosen from a plain list:
- איפה הכסף? Profit by store, market, product, day
- מה מחזיק צופים? Hooks, formats and laws, with uncertainty
- איפה אנשים נעלמים? From view to second order
- לאן הסרטונים מגיעים? Share of views in the target country
- מה חוזר ולמה? Claims, reasons, money recovered from suppliers
- מי חוזר לקנות? Refills, reorder gaps, value of the returning price
- מה המתחרים מריצים? Longest-running competitor ads, the lesson, the gap, and our answer. Never called "best"
- מאיפה מגיעים הלידים? Sources by cost per ready lead and share that bought
- מה עולה לנו? Ads, credits, subscriptions, professionals

Every question offers the same four views where they make sense: **קו** (over time), **דירוג** (ranked), **מפה** (stores × markets), **טבלה** (exact rows, CSV export). Period and store filters apply to all.

### 3. מה למדנו (Learned)
Lessons with status and sample size, experiments running now, hypotheses that failed, how well the agent's confidence matched reality, and how often the marketer's results landed inside his range.

## Decision card
| Part | Content |
|---|---|
| Question | Yes or no, in one line |
| Recommendation | כן, לא, or לא בטוח, with confidence |
| Why / against | Two facts for, the strongest reason against |
| What would change it | One fact |
| Other ways | Do nothing · smaller version · a different path |
| Price | Most it can cost, reversible or not |
| Deadline | What happens without an answer |

Buttons: אישור, דחייה, בחירה בדרך אחרת. A free-text note is optional and is stored.

## Numbers
- Net profit = orders after VAT − goods − payment and platform fees − refunds − ads with location fees + money recovered from suppliers − fixed costs. Calculated in one place and tested against `core/economics.py`.
- Currency: euro for operations, shekel for the bottom line, with the rate and date shown on request.
- Fewer than 8 items behind a rate: show the count, not a percentage.
- Data older than 24 hours: say so beside the number.

## Look
Calm paper background, dark ink, one accent for "needs you". Green and red only for money, always with a sign. Large readable numbers inside sentences instead of tiles. Works in light and dark, at 390 px and at desktop width, and by keyboard.

## Safety
- **עצור הכול** is always visible. It asks once, works immediately, and shows what still runs: refunds, replies, claims, pausing ads.
- Bound to localhost. No remote access; the phone uses Telegram.
- Text from customers and the web is escaped, never run as HTML.
