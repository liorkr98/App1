---
name: funnel-doctor
description: Finds where visitors are lost between the video and the second order, explains why with evidence, and proposes the single next fix. Use when traffic does not turn into signups or sales, and weekly for every page with visitors.
---

# Funnel doctor

## Step 1: is the measurement right?
Half of the mysteries are broken tracking. Check our orders against the events, test visitors removed, bots removed, the same time zone, one real test order.

## Step 2: where is the biggest loss in money?
For each step, compute: `visitors lost beyond our own usual rate × value of a visitor at that step`. `core/funnel.leaks` does this. Start with the largest. Compare with **our** history first. Public averages come from established brands.

`view → hold → click → page seen → scrolled to proof → cart or signup → checkout → paid → kept → bought again`

Split by market, device, traffic source and first screen before explaining anything. An average often hides one broken phone size.

## Step 3: why?
Collect three kinds of evidence, at least two must agree:
- Numbers: where exactly, for whom.
- Words: questions, chats, the one-question survey "What stopped you today?"
- Eyes: use the page yourself on a slow phone, in the local language. Then the native speaker does it aloud.

| Loss | Usual suspects |
|---|---|
| Click but no page view | Slow page, in-app browser, consent window |
| Leaves in 5 seconds | The page does not continue the video |
| Reads, no cart | Doubt: size, "will it work for mine", price shown late |
| Cart, no checkout | Delivery cost or date appears late |
| Checkout, no payment | Missing local payment method, forced account, error |
| Paid, then returned | The page promised more than the product does |

## Step 4: one fix
Order by money recovered, certainty and effort. Repair faults at once. Test opinions.

**Small numbers.** With few visitors, an A/B test says nothing. Then make big, obvious changes one after another and compare whole weeks, or ask five people to buy while you watch. State in advance how many visitors a test needs: `core/funnel.visitors_needed`. Going from 1.6% to 2% needs about 17,500 visitors **per version**. Never stop at the first good day.

## Output
The biggest leak in euro per month, the evidence, the fix, expected range, how we will know, what we ruled out.
