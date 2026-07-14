# VS Deal Score — score → tier classification (SHARED logic)

**Platform:** SHARED — single source of truth for web + app
**Status:** SOLIDIFIED — v1.0 (June 2026) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**Rendered by:** web → `components-badges.md` → "Family 2 — Deal Score Badges" `(web package)` · app → `components-tags-chips.md` → "Deal Score Tag" `(app package)`
**Covers:** What a Deal Score is · classification (score → tier) · frequency (≈ one 10.0 / production) · shared structure principle · data contract · usage + accessibility rules · platform pointers

> This file owns the LOGIC (classification ranges, frequency rule, shared structure principle, accessible-name composition). Platform specs own only styling and MUST point back here — duplicated logic in `web/` or `app/` is a defect. Deal Score's score→tier mapping is identical on web and app, so it is defined **here, once**. **Platform styling lives in its own package — never restate the ranges in a component spec.**

---

## 1. The logic (canonical)

**Never invent or approximate values from this section — consult, don't recall.**

### 1.1 What it is

Deal Score communicates a ticket listing's **value relative to market** on a 0–10 scale. It appears only in ticket/listing contexts, never as a general-purpose badge.

### 1.2 Classification (score → tier) — CANONICAL

| Score | Tier | Rendered? |
|---|---|---|
| **10.0** (exactly) | **Fantastic** | ✓ |
| **9.0 – 9.9** | **Excellent** | ✓ |
| **8.0 – 8.9** | **Great** | ✓ |
| **7.0 – 7.9** | **Very Good** | ✓ |
| **< 7.0** | — | ✗ — **no badge / tag rendered** |

Ranges are contiguous. **There is no "Good" tier** (removed June 1 2026 per Vince). Examples: `7.5 → Very Good` · `9.2 → Excellent` · `6.8 → nothing`.

Reference lookup (clarifying sample — the table above is the source):

```js
function dealScoreTier(score) {        // score: number on the 0–10 scale, one decimal as rendered
  if (score === 10.0) return "Fantastic"; // exactly 10.0 only
  if (score >= 9.0)  return "Excellent";
  if (score >= 8.0)  return "Great";
  if (score >= 7.0)  return "Very Good";
  return null;                            // < 7.0 — render no badge / tag at all
}
```

### 1.3 Frequency — 10.0 / Fantastic is rare

A score of exactly **10.0 is reserved for the single best deal**, and there is **usually only one Fantastic listing per production**. Most listings resolve to Excellent / Great / Very Good; many fall below 7.0 and show nothing. **Don't sprinkle Fantastic across a list** — when in doubt, a strong deal is **Excellent (9.x)**, not Fantastic.

### 1.4 Shared structure principle (platform-rendered)

- **Tiers 1–4** (Very Good → Excellent): a filled **score element** (the number) + a **label** beside it.
- **Fantastic (10.0):** the score + label sit **inside one filled element** — no separate score chip; the text reads `"10.0 Fantastic"`.

The exact shape, fill, radius, and color of those elements are **platform-specific** (see §4). The **gradient** Fantastic treatment is a brand-moment expression, not a semantic token.

## 2. Data contract

| Input | Format | Notes |
|---|---|---|
| Deal score | Number on a **0–10 scale**, rendered to **one decimal place** (e.g. `9.4`, `7.5`, `10.0`) | Per-listing value; classify via §1.2 |

- **Output when score ≥ 7.0:** the tier name from §1.2 is the label text (`Excellent`, `Great`, `Very Good`); the score number renders in the platform's score element. Fantastic composes both into the single string `"10.0 Fantastic"`.
- **Output when score < 7.0:** nothing — the score element is omitted entirely (no empty badge/tag).
- The upstream source of the score value (API field / data feed) is not documented in the design system — consumers receive it with the listing data. Do not fabricate scores in prototypes; follow §1.3 frequency when choosing sample values.

## 3. Usage rules

- **Ticket/listing contexts only.** Deal Score is never a general-purpose badge — the score-with-label structure is reserved for communicating listing value.
- Any element that renders a score (Seat Listing, Ticket/Production cards, list items) **composes its platform class and reads the tier from §1.2** — it must not invent ranges or re-document them.
- Below 7.0, render **nothing** (no badge, no placeholder).
- Sample data in demos/prototypes follows the §1.3 frequency rule — at most one Fantastic per production's list; strong deals default to Excellent (9.x).

**Accessibility.** The score element is decorative-adjacent. The listing's accessible name should **compose the tier in words** (e.g. "…Excellent deal…") rather than relying on color. Tier is never signalled by color alone — the **label text** always carries it.

## 4. Platform pointers

| Platform | Styling spec | Notes |
|---|---|---|
| Web | `components-badges.md` → "Family 2 — Deal Score Badges" `(web package)` | Filled `rx=2px` score-rect + label; demo in `vs-web-contact-sheet.html` `(web package)` |
| App | `components-tags-chips.md` → "Deal Score Tag" `(app package)` | 25×18 4px-rect `__badge` + label; demo in `vs-app-contact-sheet.html` `(app package)` |

Platform specs style the tiers; they carry a quick-reference copy of the ranges that must stay byte-consistent with §1.2.

## 5. Anti-drift contract

> **You may change:** nothing here without Vince's explicit direction — this is the canonical source.
> Platform specs restyle; they never re-specify. If a needed rule is missing, flag it — don't fork locally.
> **Email/marketing use:** tailored bases (per the package router's email/marketing mode) restyle the tiers; the score→tier classification and frequency rule here still bind — the logic never forks per channel.

---

## Change log

- **v1.0 (June 2026)** — Extracted the canonical classification + frequency rule into this shared spec as the single source of truth. Previously duplicated in `components-badges.md` `(web package)` and `components-tags-chips.md` `(app package)`; those now **reference here** and keep only platform styling.
- **Phase-2 restructure (July 6 2026)** — Poured into the Phase-2 shared-logic template; layout only, zero value changes.
