# Decisions

Choices made without asking, as CLAUDE.md allows. Newest first.

## 17 December 2026: dashboard redesign and new skills
- **Dashboard prototype reworked**, same spec and demo data. Fonts moved to `dashboard/fonts.css`; `dashboard/build_prototype.py` embeds them into `prototype.html`. Edit only `prototype.src.html`.
- **Two data questions added**: reviews (`מה אומרים עלינו?`) and suppliers (`איזה ספק עומד במילה?`). Both are demo data until sessions 12 and 13 produce real rows.
- **Theme and state previews sit in the footer**, not the navigation, because the spec allows only the three screens and Stop up there.
- **Eleven skills added**: `copywriting`, `pricing`, `reviews-and-proof`, `customer-content`, `pinterest`, `google-shopping`, `store-naming`, `persuasion` for marketing; `supplier-scorecard`, `money-watch`, `platform-incident` for operations. Written for this project rather than copied from public SaaS-oriented skill libraries, because those assume urgency and social-proof tactics that `compliance` forbids.
- `supplier-scorecard` and `money-watch` need numbers that no `core/` function computes yet. The skills say to build the function with a test first. Nothing in `core/` was changed.
- Facts in the new skills that carry legal weight are marked **[pro]**: Italian prize contests (DPR 430/2001), VAT set-aside, trademark registration.
