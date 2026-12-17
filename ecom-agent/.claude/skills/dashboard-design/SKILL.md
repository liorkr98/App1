---
name: dashboard-design
description: Designs and builds the local Hebrew dashboard where Lior decides and reads the data. Use for any change to the dashboard's screens, charts, wording or layout.
---

# Dashboard design

Full specification: `docs/DASHBOARD.md`. Working reference: `dashboard/prototype.html`. For reading and editing its code use `dashboard/prototype.src.html`, the same page without the embedded fonts; rebuild with `python dashboard/build_prototype.py`. Match it, then improve it.

## One idea
**The screen reads like a sentence, and every number can be opened.** Simple on the surface, deep underneath. No wall of tiles.

## Principles
1. First screen answers three questions in this order: Do I need to do anything? Are we making or losing money? What changed?
2. One main number per screen. It is **net profit after everything**, never revenue or views.
3. Any number opens the same panel: where it comes from, how it was calculated, its history, the rows behind it.
4. One dataset, several views. The switch sits on the chart: line, ranked bars, table, map of stores by markets. The question stays, the form changes.
5. Uncertainty is visible. Ranges, sample size, and a plain "too early to say".
6. Every chart has a title that states the finding: "חיות מחמד מחזיקה צופים, ניקיון לא". Not "Retention by store".
7. Money in, money out, and unknown have fixed colours. Colour is never the only signal.

## Language and layout
Hebrew, right to left, numbers left to right inside the line. Platform names in Hebrew letters. Plain words first, the professional term small beside them the first time.

## Not generic
No row of four KPI cards, no purple gradient, no icon in a circle, no donut, no sidebar with twelve entries, no "Welcome back".

## States to design, not forget
No data yet. Data is late. A source is disconnected. The agent is stopped. A test is too small to judge. Each says what it means and what to do.

## Check
Open at 390 px and at 1440 px. Can a tired person decide the first card in 20 seconds? Use only the keyboard once. Compare three displayed numbers with a direct query.
