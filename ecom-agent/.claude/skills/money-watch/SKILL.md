---
name: money-watch
description: Reconciles money weekly across shop payouts, payment fees, ad spend, supplier charges and the bank, tracks cash, VAT to set aside and the total loss limit, and raises an alarm when they disagree. Use every Monday, before any budget increase, and when a number looks wrong.
---

# Money watch

The dashboard's profit is only as true as the money behind it. Every number here comes from code and records. This skill explains, checks and alarms; it never calculates in prose.

## Weekly reconciliation
| Source | Compared with |
|---|---|
| Shop orders | Payment provider payouts, after fees and refunds |
| Ad platform spend | Our `actions` ledger and the charges on the card |
| Supplier charges | Forwarded orders, item by item |
| Refunds | Claims and returns in our records |
| Subscriptions and tools | The fixed costs list |

A difference above 2% or above 20 euro, whichever is smaller, gets a line: where, how much, the likely reason, what to check. A difference in ad spend above 10% stops spending, as in `paid-ads`.

## Cash
- Money in the bank today, money owed to us by the payment provider, money we owe suppliers and ad platforms.
- Days of runway at this week's burn.
- Payouts can be held by a payment provider. Show held money separately; it is not cash.

## Set aside
- VAT collected per market, as the accountant's route defines it **[pro]**. Shown as money that is not ours.
- Expected refunds for orders still inside the withdrawal period.

## The total loss limit
`MY_STEPS.md` holds the maximum Lior is ready to lose. Each week show: total spent so far, total returned, net, and the share of the limit used. At 75%, a card. At 100%, full stop and a review, as `PLAN.md` says.

## Exchange
Operations are in euro and the bottom line in shekels. Use one rate per day from one source, shown with its date. Never mix rates inside one report.

## Never
- Move money, pay a bill or change a payment setting. Those are Lior's.
- Put card numbers, bank details or customer data in a prompt or a log.

## Output
Reconciliation lines with differences · cash and runway · VAT and refunds set aside · loss limit used · one thing to check this week.
