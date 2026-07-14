# Vivid Seats Brand Guidelines 2026 - LLM-Optimized Markdown

**Platform:** SHARED — ships identically in the web + app packages
**Status:** CONVERTED — Brand Book 2026 (109-page source, dated 2026-05-07) · Phase-2 light-touch pass July 6 2026 (header + cross-reference hygiene only — zero design-value changes)

> **Orientation.** This file is the brand source of truth for voice & tone — Relatable · Reliable · Energetic · Entertaining · Plugged in — and for brand-level color roles, logo usage, typography rules, and photography treatment. All UI copy generation follows this file (tone-by-surface matrix, button/badge copy rules, emoji decision rules). In email/marketing mode this file's authority is ELEVATED: marketing and lifecycle surfaces follow its voice, claim-governance, and visual rules before any component-level default.

> Source: Vivid Seats Brand Guidelines 2026 (brand-book PDF)  
> Source page count: 109  
> Source PDF metadata creation date: 2026-05-07  
> Purpose: a machine-readable brand-guidelines file for LLMs, product/design assistants, copywriters, and brand QA workflows.

## How to use this file

This Markdown file has three layers:

1. **LLM application guidance layer** - approved interpretive guidance for applying the brand across product, UX, marketing, CX, and design-system decisions. This layer explains how the brand should be felt, said, proved, and governed in practice.
2. **LLM quick-reference layer** - normalized rules, constants, and decision guidance extracted from the brand book so an AI assistant can apply the guidelines quickly.
3. **Page-by-page source layer** - layout-preserved text extracted from the PDF, with visual-description notes for image-heavy pages. This keeps the updated book close to word-for-word while giving LLMs enough structure to reason over it.

When a rule in this file conflicts with casual preference, follow the source-page language and the highest-priority brand principles: reward fans, be clear, be vivid, and keep Vivid Seats feeling relatable, reliable, energetic, entertaining, and plugged in.

When an interpretive application note conflicts with the canonical source text, treat the source text as authoritative unless the project owner explicitly approves a new interpretation.

---

## Machine-readable metadata

```yaml
brand: Vivid Seats
document_title: Brand Guidelines 2026
source_document: Brand Guidelines 2026 (brand-book PDF, 109 pages)
source_pages: 109
canonical_tagline: The Most Rewarding Ticket Company
primary_brand_promise: reward every fan with live events that shape vivid moments and memories
core_positioning:
  - the most rewarding ticket company
  - the most rewarding experience
  - the most rewarding prices
  - the most rewarded fans
voice_traits:
  - Relatable
  - Reliable
  - Energetic
  - Entertaining
  - Plugged in
typeface: GT Walsheim
cta_case: Title Case
button_radius_marketing: 4px
card_radius: 8px
badge_copy_length: 4-5 short words max
logo_minimum_size:
  screen: 18px height
  print: 0.125in height
application_guidance_status: project-owner-approved interpretive notes
use_brand_positioning_connotatively: true
claim_governance_required: true
application_guidance_sections:
  - connotative_vs_overt_brand_positioning
  - felt_said_proved_framework
  - product_journey_brand_map_with_bridge_opportunities
  - rewards_visibility_intensity
  - tone_by_surface_matrix
  - brand_qa_checklist
  - hard_rules_vs_flex_rules
  - claim_governance
  - do_not_overdo_guardrails
contact: brandstandards@vividseats.com
```

---

## Source table of contents and page map

| Section | Name | Source pages |
|---|---|---:|
| 00 | Cover, contents, and asset links | 1-3 |
| 01 | Brand Positioning | 4-10 |
| 02 | Rewards | 11-18 |
| 03 | Logo | 19-33 |
| 04 | Typography, buttons, and badging | 34-51 |
| 05 | Color and gradients | 52-68 |
| 06 | Photography and cards | 69-86 |
| 07 | Key Art, triangle, iconography, and emojis | 87-99 |
| 08 | Tone and Voice | 100-107 |
| 09 | End card and contact | 108-109 |


---

# LLM application guidance

> Status: approved interpretive usage guidance for LLMs. These notes are designed to make the brand book more usable in product, UX, marketing, CX, and design-system work. They do not replace the canonical page-by-page source text.

## 1. How to apply Brand Positioning: connotative vs. overt

**Brand Positioning should usually be felt before it is said.**

`The Most Rewarding Ticket Company` is not only a tagline, headline, lockup, or campaign line. It is the underlying promise that should shape the product experience, the service experience, the visual system, the timing of messages, and the emotional impression fans take away from Vivid Seats.

### Connotative application

Use Brand Positioning connotatively when the experience should make fans *feel* the reward without explicitly stating the positioning. This is the default mode for most product surfaces.

Connotative brand application should make Vivid Seats feel:

- **Generous** - value, rewards, savings, perks, and support are visible without feeling forced.
- **Easy** - shopping, checkout, ticket access, and event-day preparation feel smooth and low-friction.
- **Trustworthy** - fans can understand what they are buying, when they will receive it, and what protections apply.
- **Exciting** - the product carries the energy, anticipation, and emotional payoff of live events.
- **Fan-first** - the experience speaks to fans as people with plans, fandoms, budgets, preferences, and real event-day needs.

In connotative moments, do not over-explain the brand. Let the UX, proof points, hierarchy, tone, and timing carry the reward message.

### Overt application

Use Brand Positioning overtly when the message should explicitly communicate the brand promise, rewards, value, or proof.

Overt brand application can include:

- `The Most Rewarding Ticket Company`
- `Buy tickets, earn rewards`
- `The most rewarding prices`
- `The most rewarded fans`
- Rewards earned, reward credits, stamps, tiers, birthday discounts, surprise seat upgrades, or app-only value.
- Approved trust and price proof such as `100% Buyer Guarantee`, `Lowest Price Guarantee`, delivery confidence, verified ticket validity, and approved proof points.

Overt messaging must be paired with a clear fan benefit or proof. Do not use the tagline as filler, decoration, or brand brag.

> **Guarantee iconography (Vince, July 8 2026):** Buyer Guarantee and guarantee claims pair with the **SHIELD family** — the seal where the placement supports it, `iconShieldCheck` at icon scale, 🛡️ in emoji contexts. Checkmarks (`iconCheck`, `iconCheckCircle`, ✅) carry success/confirmation semantics and are never guarantee marks. Canonical rule: `logos.md` (seal section, §1.4).

### Tone and Voice relationship

Tone and Voice should support Brand Positioning in two ways:

1. **For connotative messaging:** use clarity, confidence, warmth, timing, energetic restraint, and human language to make the experience feel rewarding even when the word `rewarding` does not appear.
2. **For overt messaging:** use the approved voice to state rewards, value, trust, guarantees, or fan benefit directly - but always in a way that feels useful to the fan, not self-congratulatory for the brand.

### LLM decision rule

Before writing or recommending anything, decide whether the moment should be **connotative**, **overt**, or **both**.

| Mode | Use when | Primary job | Avoid |
|---|---|---|---|
| Connotative | The fan is trying to complete a task, compare tickets, solve a problem, enter an event, or understand details. | Make the experience feel rewarding through clarity, usefulness, confidence, value, and ease. | Tagline repetition, campaign language, vague excitement, or unnecessary rewards copy. |
| Overt | The message is about rewards, price value, brand positioning, post-purchase celebration, onboarding, app value, or a clear proof point. | Say the reward/value/trust benefit directly and pair it with proof. | Brand brag before customer value; unsupported claims; overexplaining. |
| Both | The moment is a bridge between task and emotion: homepage, discovery, event detail, confirmation, rewards education, CRM, or post-event re-engagement. | Make the experience feel rewarding, then say the most useful reward/value proof at the right level of intensity. | Turning the whole surface into a rewards ad. |

---

## 2. Felt / Said / Proved framework

Use this framework to prevent LLMs from overusing brand lines without product proof. Every meaningful brand expression should be able to answer three questions:

1. **Felt:** What should the fan feel?
2. **Said:** What can the brand explicitly say?
3. **Proved:** What in the product, service, content, or visual system proves it?

| Brand pillar | Felt by the fan | Said by Vivid Seats | Proved through |
|---|---|---|---|
| The Most Rewarding Ticket Company | `This is the place that gives fans more.` | The Most Rewarding Ticket Company. | Rewards visibility, reward credits, stamps, tiers, birthday discounts, surprise upgrades, app-only value, purchase confirmation, progress reminders. |
| The most rewarding experience | `This was easy. I know what to do next. Vivid Seats gets fans.` | Smooth checkout. Tickets secured. Get there with confidence. | Fast checkout, clear ticket details, seat views, delivery expectations, parking passes, countdown itinerary, helpful notifications, support access, trusted sellers. |
| The most rewarding prices | `I found value without the hunt or second-guessing.` | Lowest Price Guarantee. Lower prices in the app. Best deal in the game. | Price labels, app-price messaging, guarantee copy, transparent ticket details, deal badging, post-purchase value proof where approved. |
| The most rewarded fans | `Every purchase moves me closer to the next event.` | Buy tickets, earn rewards. Every event gets you closer to the next one. | Reward balance, stamps, credits, tier status, earned-credit messaging, relevant post-purchase and account surfaces. |
| Trust and peace of mind | `I can rely on this. My tickets will work. Help is available.` | 100% Buyer Guarantee. Tickets guaranteed to be valid and on time. | Delivery status, order details, ticket transfer instructions, support pathways, guarantee modules, clear issue resolution. |
| Live-event emotion | `I belong in the crowd. This moment is worth it.` | See it live. More vivid moments. | Authentic photography, micro/macro event moments, culturally aware copy, personalized recommendations, countdowns, event-day prep, post-event memory and re-engagement. |

### Usage rule

When writing copy or making a UX recommendation, prioritize this order:

1. **Fan benefit**
2. **Proof**
3. **Brand line or reward message**

The tagline can open or close a message, but it should not replace the benefit or proof.

---

## 3. Product-journey brand map

Use this map to align brand behavior across product moments. Journey stages are not always linear; there is potential for **bridges** between stages. A bridge is a small copy, UI, design, notification, animation, module, or service handoff that carries the fan from one moment to the next while keeping the reward promise alive.

| Journey moment | Brand should feel like | Primary archetype | Connotative application | Overt message when appropriate |
|---|---|---|---|---|
| Entry / homepage | Exciting, welcoming, useful, fan-aware. | Super Fan + Trusted Partner | Surface relevant categories, local events, trending moments, rewards balance, and personalized pathways without making the page feel crowded. | Welcome to The Most Rewarding Ticket Company. Buy tickets, earn rewards. Lower prices in the app. |
| Discovery / browsing | Energizing, plugged in, easy to scan. | Super Fan leaning Trusted Partner | Use fan-relevant categories, event cards, badges, deal cues, and recommendation modules to make discovery feel rewarding. | Buy Tickets, Earn Rewards. Deals Available. Selling Fast. Events Under $100. |
| Search results / listings | Efficient, comparable, confidence-building. | Trusted Partner | Help fans compare quickly: date, venue, price, availability, popularity, category, and reward/value cues. | Rewards-eligible purchase cues, deal badges, price/value badges, guarantee cues when needed. |
| Event detail | Clear, helpful, exciting, trustworthy. | Trusted Partner + Super Fan | Make the event feel real and worth attending while clarifying date, time, venue, ticket options, seat views, delivery, and guarantee. | Lowest Price Guarantee, 100% Buyer Guarantee, Buy tickets, earn rewards, app value, seat or section proof. |
| Seat selection / map | Transparent, controlled, decision-friendly. | Trusted Partner | Make choices feel understandable. Prioritize seat view, price, fees where applicable, ticket quantity, restrictions, accessibility, and seller/ticket confidence. | Seat view, deals, price drops, ticket attributes, guarantee reassurance. |
| Checkout / payment | Calm, precise, secure, low-friction. | Trusted Partner | Reduce stress. Clarify what is being purchased, total cost, delivery expectations, guarantee, payment, and next steps. | Earn 1 stamp with this order. You are earning rewards toward your next event. 100% Buyer Guarantee. |
| Confirmation / post-purchase | Celebratory, reassuring, rewarding. | Super Fan + Trusted Partner | Confirm the order, celebrate the fan, show rewards earned, explain what happens next, and keep support visible. | Tickets secured. Rewards unlocked. You earned a reward credit/stamp. Every event gets you closer to the next one. |
| My Tickets / event day | Prepared, calm, useful, dependable. | Trusted Partner | Prioritize ticket access, transfer status, entry instructions, venue timing, parking, directions, support, and event-day reminders. | Tickets ready. Entry details. Parking available. Rewards progress if useful and not distracting. |
| Rewards hub / account | Generous, motivating, transparent. | Super Fan + Trusted Partner | Make progress, tiers, stamps, credits, expiration, benefits, and next action easy to understand. | Start Earning. Claim Rewards. Unlock Super Fan. Buy tickets, earn rewards. |
| Post-event | Memory-making, grateful, return-driving. | Super Fan | Acknowledge the experience, reinforce progress, and naturally point to the next vivid moment. | Another event in the books. One step closer to the next one. Every event gets you closer to the next one. |
| CRM / lifecycle | Timely, relevant, culturally aware. | Depends on intent | Match timing to fan interest, event urgency, reward status, price movement, local relevance, and lifecycle stage. | Price drop, rewards balance, app-only value, event reminder, earned credit, birthday reward. |
| CX / support | Human, reliable, precise, empathetic. | Trusted Partner | Resolve the issue first. Be warm, clear, and accountable. Make the experience feel rewarding through service, not slogans. | Rewards can be mentioned only when relevant to the order, issue, or resolution. The tagline is usually implied rather than stated. |
| Error / empty states | Helpful, concise, lightly human. | Trusted Partner | Explain what happened, preserve confidence, and give a clear next step. Use playfulness sparingly and only when stakes are low. | Rewards language only when it helps the next action; avoid promotional language in stressful failure states. |

### Bridge opportunities

Bridges can connect journey moments without requiring a full campaign module. Use them to make the brand feel consistent across the experience.

| Bridge | Connects | How it can carry the brand |
|---|---|---|
| Recently viewed / continue shopping | Discovery -> event detail -> checkout | Keeps fan momentum alive and makes returning feel effortless. |
| Favorites / follow artist, team, or venue | Discovery -> CRM -> purchase | Makes personalization feel fan-first and rewarding over time. |
| Rewards balance / progress cue | Homepage -> event detail -> checkout -> account | Turns rewards into a persistent value system rather than a one-off message. |
| Price drop / deal badge | Listings -> event detail -> checkout | Makes value visible at decision moments. |
| Guarantee reassurance | Event detail -> checkout -> My Tickets -> CX | Carries trust through high-stakes moments. |
| Ticket delivery / entry prep | Checkout -> confirmation -> event day | Converts purchase anxiety into confidence. |
| Post-event next-best action | Event day -> post-event -> discovery | Transforms a completed event into the next rewarding moment. |

---

## 4. Rewards visibility intensity rules

The source guidance says that if a fan is thinking about tickets, buying tickets, or attending an event, rewards should be visible. Use the intensity model below to decide **how visible** rewards should be.

| Intensity | Use for | How rewards should show up | Avoid |
|---|---|---|---|
| High | Rewards onboarding, rewards hub, homepage reward modules, post-purchase celebration, lifecycle rewards emails, milestone unlocks, birthday rewards, reward-credit expiration, app-only value moments. | Explicit reward language, visible balance/progress, earned value, clear next action, celebratory confirmation. | Hiding the value, vague benefit language, or failing to show proof. |
| Medium | Discovery modules, event cards, listing pages, event detail, artist/team/venue pages, favorites, recently viewed, price-drop or deal moments. | Concise reward cues, badges, short supporting copy, progress reminders, app value, price/value context. | Repeating the tagline in every card or cluttering comparison surfaces. |
| Low | Checkout support copy, order details, My Tickets, account settings, ticket transfer, event-day guidance, CX responses. | Rewards should be present only when tied to the transaction, order status, fan account, or next useful step. | Making urgent or high-trust flows feel like marketing. |
| Minimal or none | Payment failure, refund/cancellation issue, legal disclaimers, accessibility-critical instructions, safety-critical or time-sensitive entry issues. | Clarity, empathy, issue resolution, and trust come first. Rewards may be implied through service quality. | Promotional tone, jokes, or tagline use that could feel dismissive. |

### Rewards density rule

Rewards should be **consistent and constant**, but not equally loud everywhere. High-intent and celebratory moments can carry overt reward messaging. High-trust or high-stress moments should make rewards felt through helpfulness, reassurance, and resolution.

---

## 5. Tone-by-surface matrix

Use this matrix to select the right balance of Super Fan and Trusted Partner. The voice remains Vivid Seats; the tone flexes by surface, task, and fan state.

| Surface | Primary archetype | Tone guidance | Rewards posture | Avoid |
|---|---|---|---|---|
| Brand campaign / big awareness | Super Fan | Energetic, vivid, emotionally resonant, inclusive, memorable. | Overt if the concept is rewards-led; otherwise felt through the promise of live events. | Generic hype, unsupported superlatives, or celebrity-first copy that ignores the event. |
| Homepage / app home | Super Fan + Trusted Partner | Welcoming, useful, personalized, clear, plugged in. | Medium to high; reward status and next action can be prominent. | Too many competing modules or brand messages. |
| Discovery / browse | Super Fan leaning Trusted Partner | Energized, scannable, culturally aware, fan-to-fan. | Medium; badges and modules should reveal value. | Slang that dates quickly or cultural references without relevance. |
| Search / listings | Trusted Partner | Clear, comparable, efficient, low-friction. | Medium to low; keep cues short and useful. | Long copy, vague urgency, or cluttered badges. |
| Event detail | Trusted Partner + Super Fan | Helpful, confident, lightly exciting. | Medium; connect rewards to ticket decision when natural. | Burying practical details beneath excitement. |
| Seat map / seat selection | Trusted Partner | Precise, transparent, confidence-building. | Low to medium; use only if it helps decision-making. | Ambiguity around seat details, restrictions, delivery, or price. |
| Checkout / payment | Trusted Partner | Calm, secure, concise, exact. | Low; mention earned rewards only where directly relevant. | Campaign language, jokes, unnecessary emojis, or tagline-first copy. |
| Confirmation | Super Fan + Trusted Partner | Celebratory, reassuring, next-step oriented. | High; this is a natural moment to show earned rewards. | Celebration without practical next steps. |
| My Tickets / event day | Trusted Partner | Prepared, calm, service-oriented. | Low; support the fan's event-day confidence first. | Distracting from access, transfer, directions, timing, or support. |
| Rewards hub / account | Super Fan + Trusted Partner | Motivating, transparent, benefit-led. | High; rewards are the main content. | Confusing mechanics or vague progress indicators. |
| Push / SMS / lifecycle | Depends on intent | Short, timely, specific, useful, culturally aware. | Medium to high when message is reward-led; otherwise concise. | Being clever at the expense of clarity. |
| Email / newsletter | Super Fan + Trusted Partner | Structured, skimmable, useful, energetic. | Medium; use reward modules, proof, and relevant event recommendations. | Too many CTAs or unfocused value propositions. |
| CX / chatbot / help | Trusted Partner | Human, accurate, empathetic, direct. | Low; mention only if relevant to the issue or order. | Robotic tagline use or promotional tone during problem solving. |
| Error / empty states | Trusted Partner with warmth | Clear next step, low-stakes humanity, helpful recovery. | Minimal; do not force rewards. | Humor in high-stress moments; dead ends. |
| Legal / terms / transactional | Trusted Partner | Exact, compliant, plain. | Minimal; only factual and approved. | Rewriting legal meaning for personality. |

---

## 6. Brand QA checklist for LLM outputs

Use this checklist before finalizing any customer-facing or product-facing output.

### Positioning and benefit

- Does the experience or message feel rewarding before it says `rewarding`?
- Is the fan benefit clear before any brand claim?
- If `The Most Rewarding Ticket Company` appears, is it paired with proof, value, or emotional payoff?
- Does the message connect to at least one pillar: rewarding experience, rewarding prices, rewarded fans, trust, or live-event emotion?
- Is the brand helping the fan do something, understand something, feel confident, or get excited?

### Rewards

- If the fan is thinking about tickets, buying tickets, or attending an event, are rewards visible at the right intensity?
- Are reward claims specific and supported by the surface: earned credit, stamp, balance, tier, app value, birthday discount, upgrade, or free-ticket path?
- Is rewards language avoided or minimized in high-stress support, payment failure, refund, cancellation, legal, or safety-critical moments?

### Tone and Voice

- Does the tone match the surface and fan stress level?
- Is the copy human, concise, active, and useful?
- Is the voice relatable, reliable, energetic, entertaining, and plugged in without becoming forced?
- Is Super Fan energy balanced with Trusted Partner clarity?
- Are cultural references current, relevant, low-risk, and fan-centered?
- Is the language inclusive and free of ableist, violent, ageist, racist, gender-binary, or exclusionary phrasing?

### Product clarity

- Are dates, times, prices, venues, ticket details, delivery expectations, and next steps clear where relevant?
- Does the message reduce friction or uncertainty?
- Are CTAs short, direct, and in title case?
- Are error, empty, and support states actionable?

### Visual/design compliance

- Is the palette from the approved Vivid Seats brand colors?
- Are primary colors doing the main work, with secondary colors used with restraint?
- Are gradients used as subtle accents, not dominant fills, overlays, or large backgrounds?
- Is GT Walsheim used where brand typography is required?
- Are buttons centered, title case when applicable, 4px radius for marketing buttons, and padded in 8px increments?
- Are badges short, useful, and paired with an icon or emoji?
- Are logos, lockups, brandmark, rewards lockup, and partner/designation artwork unaltered?
- Is contrast sufficient for readability and accessibility?

### Claims and governance

- Are numerical claims, guarantees, partnership claims, and marketplace claims approved and current?
- Has the LLM avoided inventing proof points, superlatives, discount terms, reward mechanics, availability, or partner status?
- Are legal or program terms preserved when they carry specific meaning?

---

## 7. Hard rules vs. flex rules

LLMs should distinguish between non-negotiable brand rules and context-sensitive judgment calls.

### Hard rules

| Rule area | Non-negotiable guidance |
|---|---|
| Brand name | Write `Vivid Seats`, not `VS` or `Vivid`. The designed logo may appear as `vividseats`. |
| Tagline | Use `The Most Rewarding Ticket Company` in title case. Do not use it as unrelated filler. |
| Logo | Do not alter, stretch, split, recolor outside palette, tilt, rotate, displace, or create initials from the wordmark/brandmark. |
| Logo hierarchy | Start with the primary full logo; move down the hierarchy only when the preferred option cannot work. |
| Logo spacing and size | Maintain required clear space and minimum size rules. |
| Typeface | Use GT Walsheim for branded applications. |
| Line endings (marketing typography) | On marketing surfaces (email, campaign/landing pages, hero/carousel copy), never end a headline or copy block on an orphan/widow. Manual tuning — hand-tuned breaks, no-break spaces, copy edits — is allowed and expected on top of the CSS mechanism; in email, manual tuning is the primary tool (`text-wrap` support is poor in email clients). Mechanism + product-surface rule: `tokens/typography.md` §2.13. |
| CTA casing | CTAs use title case. |
| Buttons | Center text, use 8px padding increments, keep marketing button radius at 4px, avoid two-line button copy. |
| Badges | Badges require text plus icon or emoji; keep copy to 4-5 short words max; use brand palette and functional pairing guidance. |
| Color | Use only approved Vivid Seats colors. Primary colors should carry the main identity; secondary colors are restrained. |
| Gradients | Use gradients as accents. Do not use gradients as dominant fills, overlays, spotlights, or backgrounds that compete with content. |
| Rewards lockups and internal/partner lockups | Use provided artwork; do not alter. |
| Claims | Do not invent, update, or exaggerate claims. Use only approved, current proof. |
| Inclusivity | Avoid harmful, exclusionary, ableist, violent, racist, ageist, or gender-binary language. |
| Critical UX | In payment, legal, support, safety, accessibility, and ticket-entry contexts, clarity and accuracy override cleverness. |

### Flex rules

| Rule area | Flexible guidance |
|---|---|
| Tone intensity | Dial Super Fan energy up or down based on surface, fan intent, and stress level. |
| Rewards intensity | Rewards should be visible when relevant, but the dosage changes by moment. |
| Emoji use | Emojis can add energy in discovery, marketing, and select badges; avoid using them as the only source of critical meaning. |
| Cultural references | Use only when current, relevant, and helpful to the fan. Skip them when freshness or accuracy is uncertain. |
| Photography emphasis | Choose micro, macro, or paired imagery based on concept and space, while preserving authenticity and live-event emotion. |
| Gradient expression | Gradients may be more expressive in specialty designs, but should still support hierarchy and never overpower content. |
| Badge wording | Badge copy can flex by surface, but must remain short, helpful, and decision-oriented. |
| Overt vs. connotative brand language | Choose based on context: say the brand promise directly when proof exists; let it be felt when the task requires clarity. |

### Surface classification — landing pages are marketing assets

> Decisions log: direction Vince, July 8 2026; boundary resolved Vince, July 9 2026.

When a request is **landing-page-specific**, classify it as a marketing asset, not a product surface. That classification grants two freedoms: **decorative techniques** (gradient strokes, custom framing, expressive type moments — see the marketing-frame pattern in `marketing-frame.md`) get a lighter scope check than product work, and **bespoke one-off modules/layouts may be composed without pre-approval** — the design-system Reuse Rule operates as a strong default rather than a hard gate on landing pages. What does **not** loosen: full tokenization (`var(--vs-*)`/`var(--t-*)` only), every hard rule in §7 above (gradients as accents/strokes only, approved colors, GT Walsheim, logo and claim governance), WCAG AA, and assets-as-is. Existing components remain the starting point wherever they fit. Product surfaces are unaffected — Product UI mode stays strict.

---

## 8. Claim governance notes

Brand proof points are powerful, but they can become stale, context-dependent, or legally sensitive. LLMs must treat claims as governed content.

### Governed claim types

- Numerical scale claims, such as tickets sold, fan count, star reviews, ratings, or marketplace size.
- Guarantees, such as `100% Buyer Guarantee` and `Lowest Price Guarantee`. (Iconography: guarantee claims pair with the SHIELD family — never a checkmark or ✅; `logos.md` §1.4.)
- Price claims, app-only price claims, discount claims, or reimbursement claims.
- Rewards mechanics, such as stamps, reward credits, free tickets, expiration, tiers, surprise upgrades, and birthday discounts.
- Partnership and designation claims, such as official ticketing or fan-experience partner language.
- Superlatives or exclusivity claims, such as `only`, `best`, `most`, `lowest`, or `guaranteed`.

### Claim rules for LLMs

- Use only claims that are present in the source guidelines or otherwise explicitly supplied as approved context.
- Treat all numerical claims as date-sensitive and source-dependent. Do not update numbers from memory.
- If source materials contain conflicting proof points, do not reconcile them creatively. Preserve the approved source language or flag the conflict for human review.
- Do not invent reward amounts, discount amounts, seat upgrades, availability, price savings, delivery timing, or guarantee outcomes.
- Do not imply a fan will receive a reward, upgrade, credit, discount, or reimbursement unless the specific context supports that claim.
- Preserve legal/program meaning. Do not rewrite terms in a way that changes eligibility, timing, redemption, exclusions, or guarantee conditions.
- Prefer `fan benefit + approved proof` over broad marketplace bragging.

---

## 9. Do-not-overdo guardrails

The brand is vivid, energetic, and rewards-forward, but restraint protects trust and usability.

Do not:

- Turn every message into a rewards ad.
- Repeat `The Most Rewarding Ticket Company` when there is no benefit, proof, or emotional payoff.
- Make checkout, payment, support, ticket transfer, or event-entry flows feel like a campaign.
- Use emojis where trust, accessibility, legal clarity, or transaction accuracy matters.
- Let gradients, badges, color, photography, or motion compete with comprehension.
- Use cultural references unless they are current, relevant, and low-risk.
- Use fan-to-fan tone as an excuse for slangy, juvenile, unclear, or exclusionary copy.
- Overclaim prices, availability, rewards, guarantees, upgrades, or partner status.
- Hide practical details behind brand energy.
- Be playful in refunds, cancellations, payment failures, missing tickets, accessibility issues, or other high-stress contexts.
- Make the product feel loud when the fan needs it to feel calm.
- Sacrifice accessibility, contrast, legibility, or clear hierarchy for vividness.

### Final brand application principle

A strong Vivid Seats experience should make the fan think:

`That was easy. I feel confident. I got value. I am closer to my next live event.`

That is the connotative expression of `The Most Rewarding Ticket Company`.

---

# LLM quick reference

## 1. Brand positioning

**Core idea:** Vivid Seats is **The Most Rewarding Ticket Company**.

**Belief:** Vivid Seats is here to reward every fan with the live events that shape their most vivid moments and memories. The joy, love, thrill, anticipation, and energy are the point.

**Brand model:**

- **The most rewarding ticket company** is supported by:
  - **The most rewarding experience** - easy, smooth, effortless shopping, trusted sellers, fast fulfillment, personalization, seat views, parking passes, countdown itinerary, smooth checkout, concierge support.
  - **The most rewarding prices** - lower prices in the app, Lowest Price Guarantee, best deal in the game, no hunt/stress/second-guessing.
  - **The most rewarded fans** - real rewards, every purchase earns rewards, more shopping means more rewards, perks and credits for fan actions and milestones.

## 2. Rewards behavior

**Use rewards whenever relevant.** If a fan is thinking about tickets, buying tickets, or attending an event, rewards should be visible.

**Rewards are not a campaign; rewards are Vivid Seats.** Reinforce them consistently across marketing, product, and customer touchpoints.

**Rewards copy rule:** connect the tagline to proof. Proof can be rewards earned, value earned, exclusive perks, seamless experience, emotional payoff of attending, or free tickets.

**Good rewards-copy patterns:**

- Tickets secured. Rewards unlocked.
- Your plans = locked. Your rewards = loading.
- More games. More shows. More rewards.
- Every event gets you closer to the next one.
- Legit tickets. Real rewards. Unreal nights you'll remember.

**Avoid:**

- Starting with brand brag before customer value.
- Tacking the tagline onto unrelated copy.
- Robotic CX copy that overstates the tagline.

## 3. Logo rules

- Use the primary full logo first.
- Only move to secondary, brandmark, wordmark, or monochromatic versions if the previous option cannot be used.
- The logotype is customized GT Walsheim Bold; the letters `d` and `t` have angled ascenders.
- Full logo and wordmark clear space: at minimum, the height and width of one `v` on all sides.
- Brandmark optical centering: top equals one brandmark height; left/right equals half a brandmark; bottom equals the lower full triangle height.
- Minimum size: screen 18px height; print 0.125in height.
- Never alter the wordmark or brandmark: no new angles, recolors outside palette, stretching, tilting, displacement, split wordmark, or initials.

## 4. Typography and components

> **Type system v2.0** — March 2026. Replaces the legacy point-size guidance previously printed on pages 037–040 of the brand book. Source of truth: `vs-type-tokens.css` (CSS custom properties) in this package's token layer. Every type value in product or marketing surfaces must reference a `var(--t-*)` token — never a hardcoded size, weight, line-height, or letter-spacing.

**Typeface:** GT Walsheim, single brand typeface across product and marketing. Font-family token: `var(--t-family)` → `'GT-Walsheim', sans-serif`.

**Weights in active use** — role-bound. Never assume a heavier weight; declare it explicitly.

| Weight | Token | Role zone |
|---|---|---|
| Regular 400 | `--t-w-regular` | Nano · Detail · Minor · Body (primary) |
| Medium 500 | `--t-w-medium` | Subhead · Heading (primary) · variant for Body and below |
| Bold 700 | `--t-w-bold` | Title · Prime (primary) · variant for Body and below |
| Black 900 | `--t-w-black` | Display · Billboard · Campaign · Stage · Arena (only) |

### The √φ scale

The type scale is built on a single geometric ratio: **r = √φ ≈ 1.27202** — the square root of the golden ratio. Base = 16px. Thirteen named roles span the scale. Steps below +4 are Product UI roles; steps +4 through +8 are the Brand Expression zone (campaign headlines, key art, graphic applications).

| Step | Role | Token | Size | Primary weight | Variants | Use |
|---|---|---|---:|---|---|---|
| −2.0 | Nano | `nano` | 10px | Regular 400 | med, bold | Legal copy · notification numbers |
| −1.5 | Detail | `detail` | 12px | Regular 400 | med, bold | Overlines · tags · minor pills |
| −0.5 | Minor | `minor` | 14px | Regular 400 | med, bold | Secondary body · meta · supporting info |
| 0.0 | Body | `body` | 16px | Regular 400 | med, bold | Default paragraph · running text |
| +0.5 | Subhead | `subhead` | 18px | Medium 500 | bold, blk | Card subtitle · lead-in copy |
| +1.0 | Heading | `heading` | 20px | Medium 500 | bold, blk | Section heading · card title |
| +2.0 | Title | `title` | 26px | Bold 700 | med, blk | Page title · feature title |
| +3.0 | Prime | `prime` | 33px | Bold 700 | blk | Primary heading · H1 |
| +4.0 | Display | `display` | 42px | Black 900 | — | Campaign headline · hero — _Brand Expression begins_ |
| +5.0 | Billboard | `billboard` | 53px | Black 900 | — | Large display · key art headline |
| +6.0 | Campaign | `campaign` | 68px | Black 900 | — | Brand expression |
| +7.0 | Stage | `stage` | 86px | Black 900 | — | Brand expression · event scale |
| +8.0 | Arena | `arena` | 110px | Black 900 | — | Graphic / iconic use only |

**Weight model — minimum-weight primary:** every role's primary weight is the **minimum** weight valid for its zone. Heavier variants are explicitly named: `--t-{role}-w-{med|bold|blk}`. Letter-spacing carries a matched variant suffix (`--t-{role}-ls-{med|bold|blk}`) so counter-compression scales with stroke density.

### Token anatomy

All type values are CSS custom properties. The token prefix is `--t-{role}-{prop}`.

| Property | Token | Notes |
|---|---|---|
| `font-size` | `--t-{role}-size` | Integer rem (default). `--t-{role}-size-precise` for sub-pixel overrides in key art / editorial. |
| `line-height` | `--t-{role}-lh` | Unitless, integer-leading (rounded to nearest pixel) |
| `letter-spacing` | `--t-{role}-ls` | em — minimum-weight baseline. Variants: `-med`, `-bold`, `-blk` |
| `font-weight` | `--t-{role}-w` | Primary weight. Variants: `--t-{role}-w-{med\|bold\|blk}` |
| `text-wrap` | `--t-{role}-tw` | Subhead+: `pretty` or `balance` |
| `max-width` | `--t-{role}-lw` | Max line-width in `ch` units |
| `margin-top` | `--t-{role}-sb` | Space-before, Product UI default. Editorial: `--t-{role}--editorial-sb`. Marketing: `--t-{role}--mkt-sb` |
| `margin-bottom` | `--t-{role}-sa` | Space-after, same three contexts |
| `text-transform` (caps) | `--t-{role}-caps-tt` | `uppercase` |
| Caps `letter-spacing` | `--t-{role}-caps-ls` | φ-exponential offset nano–minor; flat +0.040em body+ |
| Caps `line-height` | `--t-{role}-caps-lh` | φ-compressed, integer-rounded (Δ −2 to −3px from default) |
| Link decoration | `--t-{role}-link-td`, `-tdt`, `-tdo`, `-tdsi` | Underline thickness + offset scale with weight |

**Rule: no hardcoded type values.** Every `font-size`, `font-weight`, `line-height`, `letter-spacing`, `margin`, and link-decoration must reference a `var(--t-*)` token. If a value is needed that doesn't exist, add it to `vs-type-tokens.css` first.

**Line endings (orphans/widows):** rule and role→`text-wrap` mapping live in `tokens/typography.md` §2.13 — product surfaces use the scalable CSS mechanism only; on marketing surfaces avoiding orphans/widows is a hard rule (§7) and manual tuning is allowed and expected.

### Casing

- **Sentence case** — default for headlines, subheads, body copy, and disclaimers. Use base `--t-{role}-ls` (no caps tokens). No additional tracking or kerning.
- **All-caps** — opt-in variant via caps token trio: `--t-{role}-caps-tt`, `--t-{role}-caps-ls`, `--t-{role}-caps-lh`. Caps LS is mathematically derived: φ-exponential offset for nano/detail/minor, flat +0.040em from body up. Don't track manually.
- **Title case** — applied at the copy level for CTAs (button labels) and the tagline _The Most Rewarding Ticket Company_. Title-case strings still use the appropriate role tokens; case is content, not styling.
- **All-lowercase** — permitted only in branded contexts (section dividers in the brand book, key art).

### Spacing contexts

Three space-before/space-after contexts per role: Product UI (`-sb`/`-sa`), Editorial (`--editorial-sb`/`-sa`), and Marketing (`--mkt-sb`/`-sa`). Pick the context that matches the surface — product UIs use the tight Product values; long-form/editorial layouts use Editorial; campaign creative uses Marketing.

### Buttons

The full button system lives in `components-buttons.md` (Primary, Secondary, Tertiary, Destructive, Ghost, Icon, FAB). Brand-level rules:

- **Border radius:** 4px (token: `--vs-radius-xs`) — every button variant, every size.
- **Padding:** 8px increments — always snaps to the 8-px grid.
- **Label type:** `--t-minor-size` / `--t-minor-lh` / `--t-minor-ls-med` / `--t-minor-w-med` (Minor at Medium 500). Centered. Title Case.
- **Icon placement:** Left of copy, 20×20 viewBox, `currentColor`, spacing per `components-buttons.md`.
- **Fills:** Solid only — no gradients on button fills, overlays, or hover spotlights.
- **Color:** Primary CTA fill is **Cobalt 450** `#1C6CDC` (token: `--vs-color-primary`). Secondary, tertiary, destructive, ghost — see component spec.
- **Don'ts:** No all-caps button labels, no tracked-out letters, no off-palette fills, no stretched proportions, no left/right-justified copy, no two-line button copy, no second typeface.

### Badges

The full badge system lives in `components-badges.md` (web package; app equivalent: `components-tags-chips.md`) (5 families: Status · Category · Price · Reward · Urgency). Brand-level rules:

- **Shape:** Pill (`--vs-radius-full` / 9999) for badge variants; rect (`--vs-radius-2xs` / 4px) for ticket-listing rails.
- **Copy length:** 4–5 short words max. Title Case where applicable. Centered.
- **Type:** `--t-detail-size` (12px) with weight + caps variant per family. Most badges use the caps variant: `--t-detail-caps-tt`, `--t-detail-caps-ls`, `--t-detail-caps-lh`.
- **Content:** Text plus an accompanying icon or emoji — never text alone. Icons use the iconography system (see `icons.md`); emojis follow the emoji guidance on pages 96–99.
- **Stroke width:** 10% of pill height when stroked.
- **Color:** Gradient strokes permitted within a single brand-color family. Fill + text follow functional-pairing rules from the color section. No raw hex — use `--vs-color-*` tokens.

## 5. Color

**Principle:** Vivid colors express passion for live events: lights, palpable energy, and the thrill of being there. The palette is broad, but use guardrails so the brand does not say too much at once.

**Typography primary colors shown in source page 54:**

| Name | Pantone | Hex | RGB | CMYK |
|---|---|---|---|---|
| Cobalt 600 | Pantone 2388 C | `#0951B6` | 9, 81, 182 | 93, 75, 0, 0 |
| Blue 600 | Pantone 640 C | `#0983B6` | 9, 131, 182 | 84, 39, 11, 0 |
| Teal 400 | Pantone 2397 C | `#13BDC3` | 19, 189, 195 | 71, 0, 27, 0 |
| Indigo 400 | Pantone 2725 C | `#5D50CB` | 93, 80, 203 | 74, 74, 0, 0 |
| Dark Navy | Pantone 282 C | `#04092C` | 4, 9, 44 | 92, 86, 50, 67 |
| White | Pantone 000 C | `#FFFFFF` | 255, 255, 255 | 0, 0, 0, 0 |

**Product interactive primary (April 2026 addition):**

| Name | Hex | RGB | Role | Token |
|---|---|---|---|---|
| Cobalt 450 | `#1C6CDC` | 28, 108, 220 | Interactive primary / CTAs (product UI) | `--vs-color-primary` |

Cobalt 450 sits between Cobalt 400 (`#277CF4`, Vivid) and Cobalt 600 (`#0951B6`, Deep) in the Cobalt family. It was introduced in April 2026 as the unified product interactive primary across Web and Mobile — replacing the legacy magenta-tinted CTA. **Magenta remains the brand/secondary expression color** in marketing, key art, and brand surfaces; it is not the product CTA fill.

**Full palette hex inventory:**

| Family | 100 Thin | 200 Light | 300 Soft | 400 Vivid | 450 CTA | 600 Deep | 800 Dark |
|---|---|---|---|---|---|---|---|
| Indigo | `#F2F0FF` | `#D9D6FD` | `#A69FE2` | `#5D50CB` | — | `#312784` | `#211A58` |
| Cobalt | `#D6E6FD` | `#AFCEFB` | `#75AAF6` | `#277CF4` | `#1C6CDC` | `#0951B6` | `#003B90` |
| Blue | `#D9F2FC` | `#B3E4F9` | `#7AD0F5` | `#27B2EF` | — | `#0983B6` | `#095888` |
| Teal | `#DAFAFB` | `#B5F5F8` | `#78E4E8` | `#13BDC3` | — | `#1C94A5` | `#086E88` |
| Green | `#E6FFED` | `#BEF2CD` | `#85E8A1` | `#4AC76D` | — | `#19AA61` | `#008442` |
| Lime | `#F3F7DE` | `#E8EF9F` | `#C4D75D` | `#94BE24` | — | `#62A10A` | `#2D6D1B` |
| Yellow | `#FFF9D6` | `#FFF099` | `#FFE75C` | `#FCD72D` | — | `#FFC000` | `#E8A93A` |
| Orange | `#FFF5F0` | `#FFD5C0` | `#FEA071` | `#FE894E` | — | `#F76E27` | `#D54700` |
| Red | `#FEECEC` | `#FFB1BA` | `#FF7079` | `#F93C3A` | — | `#DC1818` | `#9D0706` |
| Magenta | `#FBE5F3` | `#F7B4DF` | `#E07BBD` | `#CE3197` | — | `#8F1564` | `#440C36` |
| Neutrals | `#EFEFF6` | `#D3D3DC` | `#A0A2B3` | `#717488` | — | `#474B5E` | `#04092C` |

> The 450 column is a Cobalt-only product-UI addition. All other families remain on the standard 100→800 scale.

**Gradient rules:**

- Gradients are subtle accents for emphasis, depth, and hierarchy.
- Primarily use gradients as strokes or framing elements.
- Specialty gradients can be used in limited expressive ways, such as text strokes or divider lines, when they support the concept.
- All gradients should use brand-palette colors and functional pairing guidelines.
- Use monochromatic gradients from a single brand color family or two-color gradients for added emphasis.
- Gradients should never dominate the layout.
- Do not use gradients as fills, overlays, spotlights, large background areas, or content-competing effects.

## 6. Photography and cards

**Photography style:** Vivid moments should feel visceral, inspiring, and emotionally contagious. Images should preserve the feeling of being there, not merely document an event.

**Photography content types:**

- **User generated:** fan-first experience, storytelling, authentic, unfiltered, real moments, emotional contagion, socially native, legit.
- **Editorial:** real moments, real emotion, real venues, real performers, product, culturally relevant, authentic, credible.
- **Royalty free:** licensed, scalable, commercial-ready, flexible, neutral, controlled, optimized, cohesive.

**Photography do-not list:** un-relatable POV, artificial lighting, un-licensable figures, heavily retouched, not dynamic, forgettable moments, staged and posed, overly saturated.

**Cards:**

- Cards are structured visual containers for key content.
- They highlight important details, productions, or value props while maintaining organized visual hierarchy, readability, and engagement.
- Cards may be horizontal, vertical, or square.
- Image containers can live as needed inside cards.
- Card corner radius: 8px.
- When using imagery, size it appropriately inside the frame.

## 7. Key art, triangle, icons, and emojis

**Triangle:**

- The Vivid Seats triangle is perfectly equilateral; all angles are 60 degrees.
- The arrow should primarily point down, but it can point up, left, or right.
- One flat side should always sit at a 90-degree or 0-degree angle.
- Use triangle as a frame, arrow, dynamic shape, pattern, container, or emphasis device.
- Do not stretch the triangle's height or width, use a nonstandard triangle, or rotate it so no flat edge sits at 0 or 90 degrees.

**Iconography:**

- Icons are small but mighty visual cues for information or function.
- Icons should be ownable, consistent with the brand identity, intuitive, simple, direct, and functional in small spaces.
- The icon library is hosted through FontAwesome.

**Animated iconography:**

- Use animated icons to bring energy to digital touchpoints, reinforce rewards positioning, guide attention, communicate actions, and add personality/consistency.
- Use smooth ease-in/out animation.
- Use minimal scale or bounce for interaction emphasis.

**Emojis:**

- Use emojis to amplify emotion, signal energy/fandom, clarify quickly in mobile/push/social, and feel curated rather than cluttered.
- Do not let emojis overwhelm copy, undermine trust/clarity, appear in checkout, feel juvenile/random, or replace critical information.
- Guiding principle: If removing the emoji changes meaning, it should not be there.
- Use emojis in push notifications, social captions, marketing emails/subject lines, celebratory moments, urgency/excitement, and categories.
- Use icons for checkout, my tickets, payment, app/website navigation, status indicators, educational content, and anything where scalability, accessibility, clarity, or trust is required.
- **Guarantee rows (Vince, July 8 2026):** in marketing email/social, Buyer Guarantee / guarantee claims pair with **🛡️, never ✅** — the checkmark is a success/confirmation mark, not a guarantee mark. In-product the pairing is the SHIELD family (`iconShieldCheck` at icon scale; the seal per its two permitted placements). Canonical rule: `logos.md` §1.4.

## 8. Tone and voice

**Voice traits:**

- **Relatable:** speak like real fans because we are real fans; grounded, conversational, easy to connect with.
- **Reliable:** clear, legit, accurate, trustworthy.
- **Energetic:** dynamic, upbeat, always in motion; reflect anticipation and buzz.
- **Entertaining:** engage with quick jokes, clever turns of phrase, cultural nods.
- **Plugged in:** current, informed, trend-aware, and close to what fans care about.

**Archetypes:**

- **Super Fan:** fan-to-fan, energized, celebratory, inspiring, heart-on-sleeve, inclusive.
- **Trusted Partner:** reliable, informed, clear, simple, focused on best seats, best price, peace of mind, and rewards.

**Writing style tips:**

- Write out Vivid Seats, not VS or Vivid. Designed logo may appear as vividseats.
- Use American English.
- Keep it positive; inspire rather than drive FOMO.
- Use active voice.
- Do not hyphenate or capitalize email, website, online, internet, Wi-Fi mid-sentence.
- CTAs are always title case.
- Use contractions; they are conversational and friendly.
- Use the serial/Oxford comma.
- Use en dash for ranges; use em dash for other instances.
- Spell out numbers starting sentences and conventionally spelled numbers; use numerals for percentages.
- Spell out city names unless pressed for space; write USA, not U.S.A.
- Avoid acronyms if fans might not know them; spell them out first.
- Use proper pronouns; use they/them if unsure.
- Avoid violent, mental-health, ableist, ageist, racist, or gender-binary language.

---

# Visual descriptions by page

The following notes describe important visual content, examples, diagrams, and application montages that may not be fully captured by PDF text extraction.

- **Page 001:** Cover: vividseats full-color logo on Dark Navy background with title Brand Guidelines 2026.
- **Page 002:** Table of contents laid out in two columns.
- **Page 003:** Asset links page with buttons for Logo, Font, Branded Templates, Icons, and Email Signatures.
- **Page 004:** Section divider: fan photography with oversized lowercase brand positioning type.
- **Page 007:** Campaign-style lockup showing the logo, live-event imagery, badges, heart icon, and the tagline The Most Rewarding Ticket Company.
- **Page 009:** Brand model diagram: the most rewarding ticket company is supported by rewarding experience, rewarding prices, and rewarded fans.
- **Page 010:** Three horizontal brand pillars: The most rewarding experience, The most rewarding prices, and The most rewarded fans.
- **Page 011:** Section divider: concert photo with oversized rewards type.
- **Page 012:** Rewards reinforcement guidance paired with a card mockup for The Most Rewarding Ticket Company.
- **Page 014:** Rewards application montage across email, app, web, signage, digital banners, and badge/sticker assets.
- **Page 018:** Before/after mobile examples showing a homepage section retitled from Trending Near You to Buy Tickets, Earn Rewards.
- **Page 019:** Section divider: festival photo with oversized logo type.
- **Page 020:** Full-color vividseats logo example on a light background.
- **Page 021:** Logo spacing example using the full-color vividseats logo.
- **Page 022:** Four logo options: full logo, brandmark, wordmark, and monochromatic.
- **Page 023:** Logo hierarchy visual: primary, secondary, tertiary brandmark, and wordmark.
- **Page 024:** Clear-space diagram for the full logo using the height and width of one v.
- **Page 025:** Clear-space diagrams for wordmark and brandmark, including social-avatar exception note.
- **Page 026:** Size and scale examples for logo reduction.
- **Page 027:** Logo applications montage across social, push, watch, out-of-home, app icon, and web address contexts.
- **Page 028:** Logo do-not examples with red slashes over altered marks.
- **Page 029:** Rewards logo lockup examples, centered and left justified.
- **Page 030:** Vividcheers type treatment examples in light and dark mode.
- **Page 031:** Internal logo examples for vivid tech, vivid cares, vivid cheers, vivid cleats, vivid social, vivid pride.
- **Page 032:** Partnership lockup spacing diagrams with partner logo placeholders.
- **Page 033:** Designation lockup examples for Official Ticketing Partner and Official Fan Experience Partner.
- **Page 034:** Section divider: concert photography with oversized typography type.
- **Page 035:** GT Walsheim section page with large type treatment.
- **Page 036:** Typeface specimen for GT Walsheim weights and character set.
- **Page 037:** Type hierarchy chart showing headline, subhead, body, and footnote scale.
- **Page 038:** Line-spacing examples for headline, subhead, small/body, and disclaimers.
- **Page 039:** Letter-spacing examples indicating zero kerning/tracking for sentence case.
- **Page 040:** Casing page showing sentence case, lowercase, all caps with tracking, CTA title case, and tagline title case.
- **Page 041:** Type hierarchy example using Lady Gaga key art and a Get Tickets button.
- **Page 042:** Typography application montage across promotional, app, and ticket-detail contexts.
- **Page 043:** Button specs diagram with 4px radius and icon/copy spacing.
- **Page 044:** Button options for primary, secondary, and link buttons across dark and light backgrounds.
- **Page 045:** Button do-not examples including all caps, tracking, wrong typeface, off-brand colors, stretching, and two-line buttons.
- **Page 046:** Badging overview with concert photo and example badges: In Your Area, Deals Available, Add To Faves.
- **Page 047:** Badge/chip wall showing categories with emoji and selected states.
- **Page 048:** Badging type examples: text only, emoji + text, numbers/prices, icon + text.
- **Page 049:** Guidance comparing emoji badges versus iconography badges.
- **Page 050:** Badging specs diagrams for stroke width, gradient stroke, fill, and text color.
- **Page 051:** Badging/application montage across social, product cards, emails, tickets, and sell-your-tickets creative.
- **Page 052:** Section divider: event activation photo with oversized color type.
- **Page 054:** Primary color bars for Cobalt 600, Blue 600, Teal 400, Indigo 400, and Dark Navy, with Pantone, Hex, RGB, and CMYK.
- **Page 055:** Full secondary palette matrix across Indigo, Cobalt, Blue, Teal, Green, Lime, Yellow, Orange, Red, Magenta, and Neutrals.
- **Page 056:** Color application montage across tickets, product, web, office/environmental, and digital signage.
- **Page 057:** Color usage balance chart showing primary colors dominating with smaller secondary/gradient accents.
- **Page 058:** Warm/cool and light/dark color theory diagram.
- **Page 059:** Functional color pairing examples using square color blocks.
- **Page 060:** Functional color pairing swatch grid.
- **Page 061:** Gradient applications: strokes and outlines, photo frames, cards, and badges.
- **Page 062:** Gradient color examples showing monochromatic and two-color gradients from brand palette.
- **Page 063:** Gradient do-not examples: no fills, overlays, spotlights, large backgrounds, or competing gradients.
- **Page 064:** Gradient/color applications montage across lowest price guarantee, app profile completion, email, tickets, and promos.
- **Page 065:** Logo color do/dont examples showing when to use one-color wordmark over colored backgrounds.
- **Page 066:** Symbol color do/dont examples showing acceptable and unacceptable brandmark background pairings.
- **Page 067:** Wordmark logo suite across Indigo, Dark Navy, Teal, Blue, Cobalt, and image backgrounds.
- **Page 068:** Monochromatic lockups across primary colors, white, and Dark Navy.
- **Page 069:** Section divider: stadium/fan photo with oversized photography type.
- **Page 070:** Photography style page pairing descriptive text with performance image.
- **Page 071:** User-generated section divider with sports fan photo.
- **Page 072:** User-generated keyword page emphasizing fan-first, authentic, unfiltered, real moments, emotional contagion, socially native, and legit.
- **Page 073:** User-generated examples: fan reactions, atmosphere, selfies, brand moments, vibes, fan fits, big plays and big notes, seat views.
- **Page 074:** Editorial section divider with performance/stage photography.
- **Page 075:** Editorial keyword page emphasizing real moments, emotion, venues, performers, product, cultural relevance, authenticity, credibility.
- **Page 076:** Editorial example labels: properly licensed, un-edited, immersive, timely.
- **Page 077:** Royalty-free section divider with football team/stadium image.
- **Page 078:** Royalty-free keyword page emphasizing licensed, scalable, commercial-ready, flexible, neutral, controlled, optimized, cohesive.
- **Page 079:** Royalty-free examples: athletes, atmosphere, arrival to encore, in the moment, authentic lighting, fan POV.
- **Page 080:** Photography do-not grid: unrelatable POV, artificial lighting, un-licensable figures, heavily retouched, not dynamic, forgettable moments, staged and posed, overly saturated.
- **Page 081:** Cards page showing a structured visual container and card with Lady Gaga event details.
- **Page 082:** Card size page showing horizontal, vertical, and square cards, image ratios, 4px details, and 8px card corner radius.
- **Page 083:** Sample cards across app, web, CRM module, and CTA block examples.
- **Page 084:** Card do-not examples: title overflow, circle thumbnails, date overlap, and improper text wrapping/truncation.
- **Page 085:** Product/app montage showing event cards, Spotify connection, and rewards/search UI.
- **Page 086:** Collage search bar composition with artist, sports, and performer images.
- **Page 087:** Section divider: stadium/fan photo with oversized key art type.
- **Page 088:** Triangle geometry page showing equilateral triangle and 60-degree rule.
- **Page 089:** Triangle usage examples: arrows, patterns, container/framing device, and emphasis.
- **Page 090:** Triangle do-not examples for stretching, nonstandard triangle, and incorrect rotation.
- **Page 091:** Key art applications montage across free tickets, Lowest Price Guarantee, app-only promo, partnerships, and LA Galaxy.
- **Page 092:** Iconography page with icon set and access button for icon library.
- **Page 093:** Iconography application montage across app onboarding, buyer guarantee, in-app exclusive, ticket listing, and rewards benefit UI.
- **Page 094:** Animated iconography guidance with mobile animation examples.
- **Page 095:** Animated iconography application examples in Dark Navy/Indigo app contexts.
- **Page 096:** Emojis guidance page with emoji examples and do/dont principles.
- **Page 097:** Emoji do-not examples for selection and styling, including inconsistent device rendering and overuse/clutter.
- **Page 098:** Emojis application examples across category filters, event cards, email/social, and itinerary alert.
- **Page 099:** Emojis vs. Iconography comparison for where emojis and icons are best used.
- **Page 100:** Section divider: fan/dance photo with oversized tone and voice type.
- **Page 101:** Tone and voice intro statement inside a blue panel.
- **Page 102:** Tone and voice page defining tone versus voice.
- **Page 103:** Our Voice page listing Relatable, Reliable, Energetic, Entertaining, and Plugged in.
- **Page 104:** Archetypes page comparing Super Fan and Trusted Partner.
- **Page 105:** Do/dont cards for Keep It Simple, Talk Like A Human, and Be Inclusive.
- **Page 106:** Style tips page with house rules for writing, cases, hyphens, numbers, locations, inclusivity, and more.
- **Page 107:** Tone/voice applications montage across app promo, push, checkout, and support examples.
- **Page 108:** End card with app icon over concert crowd/confetti photo.
- **Page 109:** Final contact slide with brandstandards@vividseats.com on Dark Navy.

---

# Page-by-page source transcription

The following source text is extracted from the PDF with layout preserved as much as possible. Image-heavy pages may have little or no extractable text; use the visual description notes above for those pages.

## Page 001 - Brand Guidelines 2026

**Visual description:** Cover: vividseats full-color logo on Dark Navy background with title Brand Guidelines 2026.

```text
Brand Guidelines 2026
```

## Page 002 - Table of contents

**Visual description:** Table of contents laid out in two columns.

```text
Table of contents
01
   Brand Positioning
   05
   Color

02
   Rewards
             06
   Photography

03
   Logo
                07
   Key Art

04
   Typography
          08    Tone and Voice
```

## Page 003 - Links to

**Visual description:** Asset links page with buttons for Logo, Font, Branded Templates, Icons, and Email Signatures.

```text
Links to
         Logo


download

assets             Font




             Branded Templates




                   Icons




              Email Signatures
```

## Page 004 - brand positioning

**Visual description:** Section divider: fan photography with oversized lowercase brand positioning type.

```text
brand positioning
```

## Page 005 - There’s nothing more rewarding than live events. The unforgettable moments we

```text
There’s nothing more rewarding than live events. The unforgettable moments we
share with our closest friends, family, and total strangers.



A stand-up set that makes your cheeks hurt.

A festival night that turns into a story you’ll never forget.

A fourth-quarter comeback that shakes the whole stadium.

There’s nothing like screaming the lyrics to your favorite song with thousands of
fans to make you feel like you’re part of something bigger than yourself.





                                                                                    Manifesto
These shared experiences bring us together in the most powerful way.

From Broadway shows to baseball games, it all starts with a ticket.



At Vivid Seats, we’re proud to be the most rewarding ticket company.
From the most rewarding prices to the most rewarding experience,

we reward fans more than anyone else.



More rewards. More excitement. More vivid moments.
```

## Page 006 - Our Belief

```text
                Our Belief



  We’re here to reward every fan with the live events


 that shape their most vivid moments and memories.




The joy, the love, the thrill, the anticipation, the energy.

       We’re your ticket to something rewarding.





                    You have choices.


           Let us reward you for choosing us.
```

## Page 007 - 10.0 Fantastic

**Visual description:** Campaign-style lockup showing the logo, live-event imagery, badges, heart icon, and the tagline The Most Rewarding Ticket Company.

```text
                                      10.0 Fantastic




The Most          💰 Deals Available



Rewarding

Ticket Company.
```

## Page 008 - we are vividseats.

```text
  we are vividseats.
           Inclusive.
                              adjective
                    Your place in the crowd.



Not just the brand, but all fans.   1. producing powerful feelings or strong,     Your view of the action.


                                           clear images in the mind.


                                                                                     Your story to tell.




                                    2. (of a color) intensely deep or bright.





                                         From the Latin word “vivere,”



                                             which means “to live”
```

## Page 009 - brand

**Visual description:** Brand model diagram: the most rewarding ticket company is supported by rewarding experience, rewarding prices, and rewarded fans.

```text
brand
         the most                   the most
        rewarding
                 rewarding

        experience                   prices
                      the most

                     rewarding

                        ticket
                      company
our
                       the most
                      rewarded

                         fans
```

## Page 010 - Our Brand                                     This is how we deliver on being the most rew

**Visual description:** Three horizontal brand pillars: The most rewarding experience, The most rewarding prices, and The most rewarded fans.

```text
Our Brand                                     This is how we deliver on being the most rewarding ticket company.




1
                  We make the shopping experience easy, smooth, and effortless. Because buying tickets shouldn’t come with stress, long queues or sold out seats. We have the
                  most tickets at every price point, the best selection from sellers you can trust, and the fastest fulfillment. As fans ourselves, we get you, we speak your
    The most      language, and we’re right there with you giving you the most rewarding experience. That’s why we personalize every touchpoint, helping you
    rewarding     discover events that you’ll actually care about, perfectly tailored to your interests and fandoms 🎤. Courtside or nosebleeds, we’ll show your seat view

    experience    in every section. No surprises. Parking passes 🚙 and a countdown itinerary that saves the day. A smooth and fast checkout experience each and every time.
                  Concierge support on speed dial. There’s a reason we have 140 million tickets sold, 19 million fans and over 1 million 5-star reviews ⭐. And we built
                  an experience to get you there every step of the way. Vivid Seats is legit.





2   The most
    The most

    rewarding
    rewarding

    prices
    prices
                  Lower prices in the app is just one more way we reward our most loyal fans 🫰. We don’t just promise great prices, we guarantee them. Our Lowest
                  Price Guarantee means you’re always getting the best deal in the game, without the hunt, stress, or second-guessing. If you find it cheaper, we fix it. If you
                  buy with us, you win. We believe tickets should come with bragging rights so make the easy choice and shop in the Vivid Seats app 📱 .




3   The most

    rewarded

    fans
                  We’re not like other ticket companies. We’re the only one with real rewards☝️. We step up where other ticket companies step down and deliver fans the
                  rewards they deserve. And because game recognizes game, every purchase earns you rewards. The more you shop, the more we reward you, it’s our way of
                  saying thanks. We show up with REAL perks, REAL rewards, and REAL love for the people in the seats. Its your birthday? Reward. Fill out your fan profile?
                  Reward. Another order this month? Reward. Just for the heck of it? Reward. We're the most rewarding ticket company, so why buy tickets 🎟️
                  anywhere else?
```

## Page 011 - rewards

**Visual description:** Section divider: concert photo with oversized rewards type.

```text
rewards
```

## Page 012 - Reinforcing rewards

**Visual description:** Rewards reinforcement guidance paired with a card mockup for The Most Rewarding Ticket Company.

```text
Reinforcing rewards
If there’s a moment to mention rewards, take it.

Rewards aren’t a campaign, they are Vivid Seats.
That means we reinforce them consistently and constantly
across marketing, product, and customer touch points.


                                                                     The Most

                                                                     Rewarding

                                                                     Ticket

Our mindset:
If a fan is thinking about tickets, buying tickets, or attending


                                                                     Company
an event… rewards should be visible.



Why it matters:                                                      Benito on stage.

     Reinforces our differentiation from other ticket companies
     Rewards in your account.

                                                                     Memories, guaranteed.

     Builds repeat purchases (“Buy here, earn here”)

     Increases perceived value of every ticket purchase
               Start Earning
     Makes us feel generous and customer-first

     Supports the promise behind the tagline
```

## Page 013 - Rewards lockup

```text
Rewards lockup
Our rewards tagline is typically provided as artwork and should follow title casing guidelines. The logo paired with the
rewards tagline follows the spacing and styling of our designation lockups.




                                     The Most Rewarding Ticket Company
```

## Page 014 - Vivid Seats

**Visual description:** Rewards application montage across email, app, web, signage, digital banners, and badge/sticker assets.

```text
Vivid Seats
To: Elyce Heffez
One More Step to $10 Off 🙌                                                             🚨 B      u lls schedule ust droppe         j                                                        d

                                                                                                                                                                                            Search y artist, team, or venue
                                                                                                                                                                                                       b
                                                                                                                                                                                                                                       100   million sold, 100 Buyer uarantee Learn More
                                                                                                                                                                                                                                                             %     G               .        .




                                                                                                                                                                                                                                                                                                     Trending         ports
                                                                                                                                                                                                                                                                                                                      S           Concerts          Theater Comedy
                                                                                                                                                                                                                                                                                                                                                                 &




Today at 9:00 AM                                                                       Seats dropped. Rewards

                                                                                                                                                      R    ollin tones ickets
                                                                                                                                                                           g S                         T

                                                                                                                     uts or
                                                                                       included. Tap to get tickets G➡️                                                    l   d Tour
                                                                                                                                                                ,3 2 fans recently purchased
                                                                                                                                                              10 0




       The Most Rewarding Ticket Company
                                                                                                                                                            i ets
                                                                                                                                                          T ck                 P   ar ing
                                                                                                                                                                                       k




    Claim your rewards.
                                                                                                                                  Rolling Stones doesn t have any events happening now

  Access tickets in the App.
                                                                                                                                                                                               ’

                                                                                                                                                          Sign up to get noti ied a out ne events                                                                              G   et Tour Updates
                                                                                                                                                                                                                                                                                                                e ost Rewarding Ticket Company
                                                                                                                                                                                   f       b       w       .

                                                                                                                                                                                                                                                                                                          Th M
                                                                                                                                                                                                                                                                                                          100 mi ion so d, 100 uyer uarantee
                                                                                                                                                                                                                                                                                                                 ll       l       % B       G            .


                                                                                                                                                      Rolling Stones ans also liked
                                                                                                                                                                                f
                                                                                                                                                                                                                                                                                                                 Tic ets guaranteed to e va id and on time
                                                                                                                                                                                                                                                                                                                      k                     b   l                        .



                                                                                                                                                                                                                                                                                                                 Loved and trusted y over 0 mi ion ans
                                                                                                                                                                                                                                                                                                                                        b       3   ll       f       .



                                                                                                                                                                                                                                                                                                                 The on y tic et re ards program around
                                                                                                                                                                                                                                                                                                                          l   k     w                            .




 Congrats. You earned a reward credit.                                          9:41
                                                                                                                                                      Sh k a ira                                                a ri a arpenter
                                                                                                                                                                                                               S b n C                                   Avril Lavigne
                                                                                                                                                      Mon Sep 18 7:30 PM                                       Tue Sep 19 7:30 PM                         ed Sep 20 7:30 PM
                                                                         $90 Rewards                       Chicago, IL
                                                                                                                                                                       •                                                     •                           W                 •

                                                                                                                                                      United Center                                            United Center                             United Center
                   Claim Rewards
                                                                                F   ind artist, team, or venue
                                                                                                                                      Map
Order Details                                                                ✨ Explore BETA      ⚾S    ports       🎸     Concerts           🎭   Theater
                                                                                                                                                      B   illy Eilish
                                                                                                                                                                                    😂          Comedy
                                                                                                                                                                                                               N   oah a han                             P   nk
                                                                                                                                                                                                                                                                                                                                                                                Create Account
                                                                                                                                                       ri ep 22 7:30 PM Label
                                                                                                                                                      F S          •                                           Mon Sep 18 7:30 PM•                       Tue Sep 19 7:30 PM
                                                                                                                                                                                                                                                                       •




                                                                         re di g ear You
                                                                                                                                                      United Center                                            A pine Va ey Music Theatre                United Center

                                                                                                                               Clear
                                                                                                                                                                                                                l       ll




                                                                         T n n N



                                                                                                 W E LC   OME TO
                                         DJ                                                Th Me ost Rewarding                        Diplo
Order #27489733                                                                                 i et Company
                                                                                                                                                                                                                                                                                                                                                                                  m
                                                                                             T ck
                                         Mon Sep 18 • 7:30 PM                                                                         Mon Sep 18 • 7:30 PM
Olivia Rodrigo
Thu, Mar 10 • 8:00pm • Moda Center
                                         Venue Name                                              S  tart Earning                      Venue Name
                                                                                                                                                                                                                                                                                                                                                                             r e wao s t

                                           F   rom $100    ent Tagging
                                                          Ev                                                                           F   rom $100            Ev  ent Tagging                                                                                                                                                                                                      rdin         g
                                                                         F   avorites Near You                                S   ee All
           🤑 Buy tickets, earn rewards                                                 Sz  a                                                          Sz     a
           🤑 buy tickets, earn rewards                                                 Wed Feb 22 • 8:00 PM                                           Wed Feb 22 • 8:00 PM
                                                                                       United Center, Chicago, IL                                     United Center, Chicago, IL

          ur ewards are
                   R                                                                    From $100     Event Tagging                                    From $100     Event Tagging
```

## Page 015 - THE MOST REWARDING EXPERIENCE                                               THE MOST REWAR

```text
 THE MOST REWARDING EXPERIENCE                                               THE MOST REWARDING PRICES
 140 million tickets sold
                                                   Lowest Price Guarantee

 19 million fans
                                                            Lower prices in the app

 Over 1 million 5-star reviews
                                              Lower prices in the app, guaranteed

 Legit tickets for legit fans
                                               Lower prices in the app is just one more way we reward our most loyal fans.

 BBB accredited with an A+ rating
                                           Found a cheaper ticket after buying? We’ll pay you 115% of the difference.

 Award-winning customer service
                                             Find a lower ticket price (good luck!)

 100% Buyer Guarantee
                                                       We’re giving you the best deal in the game, only in the app.
 Official Ticketing Partner of ESPN



The most rewarded fans
Buy tickets, earn rewards                                                                           REASONS TO BELIEVE (RTB)

                                                                                The Most Rewarding

Free birthday discount
Surprise seat upgrades

The more tickets you buy, the more you can save

                                                                                  Ticket Company
We give away free tickets away every single week in our app

We’re the only ticket company with a rewards program

We're the most rewarding ticket company, so why buy tickets anywhere else?
```

## Page 016 - Rewards copy do’s and dont’s

```text
Rewards copy do’s and dont’s
Close or open with it                                                                                                 Pair with proof


  The tagline works best as a reinforcement. Use it as an introduction, sign-off or                                     Always connect the tagline to a benefit, something tangible or emotional.

  concluding statement. Can pair with our logo if given space or time.
                                                                                                                        Proof can be:


  Use it:
                                                                                                              R ewards earned
            Exclusive perks
                  Emotional payo ff of attending


      In push notifications

                                                                                                                         Value earned                Seamless experience               Free tickets
                                                                  Landing pages

      In email headers, newsletters, or footers
                  After ticket confirmation or celebration moments

      Within badging or content cards
                            Within the post purchase experience
                  Transactional proof example
                                     Behavior proof example

      Surprise and delight (ex: 404 error page)
                 Within CX or the chatbot

                                                                                                                        You just earned $25 in rewards! That's why they                  Every event gets you closer to the next
  Example:                                                                                                              call us the most rewarding ticket company.

                     one. The most rewarding ticket company.


  Don’t just see Bad Bunny. Earn your way to                     More games. More shows. More rewards.
  his next show. The most rewarding ticket                       The most rewarding ticket company.
  company.



                                                                                                          Emotional proof example
                                         Value proof example

  Another event in the books. One step closer                    We’re the most rewarding ticket company.               Show up for your team. Sing every word. Walk                     Legit tickets. Real rewards. Unreal nights
  to the next one! The most rewarding ticket                     Why buy tickets anywhere else?                         away with rewards for doing what you love. The                   you’ll remember. The most rewarding
  company.                                                                                                              most rewarding ticket company.
                                  ticket company.





  Don’t:
                                                                                                                   Don’t:


  Start with brand brag before customer value. Feels like filler, not reinforcement.
                                       Have no connection between claim and benefit.

  Example: The most rewarding ticket company. Buy tickets now.                                                              Example: Best seats available. The most rewarding ticket company.
```

## Page 017 - Rewards copy examples

```text
Rewards copy examples
Push notifications
                                     Checkout confirmation


Good
                                                   Good


Your plans = locked. Your rewards = loading.
           Tickets secured. Rewards unlocked. 🎉


That’s why we’re the most rewarding ticket company.

   You're earning rewards toward your next event,


                                                        just for you from the most rewarding ticket company.



Bad


The most rewarding ticket company.                      Bad


Tickets on sale now.                                    Order complete. We are the most rewarding ticket company.





                                                        CX response

Marketing email

                                                        Good

Good

                                                        I’ve confirmed your tickets and you’ll still receive rewards from this purchase.
Step one: Tickets. Step two: Rewards.

                                                        We want every experience to feel rewarding from start to finish.

First comes tickets, then comes fun...and rewards.


                                                        (Tagline implied naturally — doesn’t need to be verbatim every time)





Bad

                                                        Bad

We sell tickets for thousands of events.
                                                        Thank you for contacting the most rewarding ticket company there is.

The most rewarding ticket company there is.

                                                        (Sounds robotic or scripted)
(No reward tie-in)
```

## Page 018 - Before:                                                                                   

**Visual description:** Before/after mobile examples showing a homepage section retitled from Trending Near You to Buy Tickets, Earn Rewards.

```text
Before:                                                                                                                             After (with rewards):

                                   9:41                                                                                                                                 9:41




                               Trending Near You                              See a   ll                                                                            Buy Tickets    , Earn Rewards                  See a   ll




 Production Name can be up to 2                                                                                                       Production Name can be up to 2           Don’t just see Bey. Earn your
 lines. Truncate with elipsis if
                                          Queen Bey is back                                Lady                                       lines. Truncate with elipsis if          way back to her next show.                       Lady
 Mon Sep 18 • 7:30 PM
 more...                                                                                   Mon Sep 18 • 7:30 PM                       Mon Sep 18 • 7:30 PM                                                                      Mon Sep 18 • 7:30 PM
                                           Get Beyoncé Tickets                                                                        more...
                                                                                                                                                                                Get Beyoncé Tickets
 Venue Name                                                                                Allstate                                   Venue Name                                                                                Allstate




                               Favorites Near You                           See More                                                                                Favorites Near You                           See More




                                           Sza                                                         Sza                                                                      Sza                                                         Sza
                                           Wed Feb 22 • 8:00 PM                                        Wed Feb 22 • 8:00 PM                                                     Wed Feb 22 • 8:00 PM                                        Wed Feb 22 • 8:00 PM

                                           United Center, Chicago, IL                                  United Center, Chicago, IL                                               United Center, Chicago, IL                                  United Center, Chicago, IL




                                           Lizzo                                                       Lizzo                                                                    Lizzo                                                       Lizzo
                                           Fri Dec 30 • 8:00 PM                                        Fri Dec 30 • 8:00 PM                                                     Fri Dec 30 • 8:00 PM                                        Fri Dec 30 • 8:00 PM

                                           United Center, Chicago, IL                                  United Center, Chicago, IL                                               United Center, Chicago, IL                                  United Center, Chicago, IL




                                           Chicago Bulls                                               Chicago Bulls                                                            Chicago Bulls                                               Chicago Bulls
                                           Sat Jan 7 • + 21 Dates                                      Sat Jan 7 • +21 Dates                                                    Sat Jan 7 • + 21 Dates                                      Sat Jan 7 • +21 Dates

                                           Soldier Field, Chicago, IL                                  Soldier Field, Chicago, IL                                               Soldier Field, Chicago, IL                                  Soldier Field, Chicago, IL




                               Continue Shopping                            See More                                                                                Continue Shopping                            See More




                                   Shop          Tickets            P ayl              Me                                                                               Shop          Tickets            P ayl              Me
```

## Page 019 - logo

**Visual description:** Section divider: festival photo with oversized logo type.

```text
logo
```

## Page 020 - Logo

**Visual description:** Full-color vividseats logo example on a light background.

```text
Logo
Our logotype is customized GT Walsheim Bold. The letters "d" and "t" have angled ascenders. The wordmark and brandmark
are designed to scale to small sizes while maintaining readability both on screen and in print. Use this logo for all primary
communications. This version with dark navy lettering should be used only on light backgrounds.
```

## Page 021 - Logo spacing

**Visual description:** Logo spacing example using the full-color vividseats logo.

```text
Logo spacing
Our logotype is customized GT Walsheim Bold. The letters "d" and "t" have angled ascenders.

The wordmark and brandmark are designed to scale to small sizes while maintaining readability

both on screen and in print.
```

## Page 022 - Logo

**Visual description:** Four logo options: full logo, brandmark, wordmark, and monochromatic.

```text
Logo
                                FULL LOGO                                                                                    BRAND MARK




options
Our logo should ideally appear
against a background of either our
brand colors or light or dark parts
                                                                                                                                   The brandmark is intended to be used as a stand-alone element.

of images which allow enough                                                                                                       Consider it shorthand for our main wordmark, and use it sparingly.
contrast for clear logo visibility.

                                      WORD MARK                                                                                    MONOCHROMATIC




                                      In the hierarchy of our branding, the wordmark on its own should only be used if all other   The monochromatic version of our logo should only be used if there are no opportunities to
                                      marks do not work. While the wordmark conveys our brand name, it isn’t as vibrantly          use the full color mark — in single-color screen printing, for example. Never use the
                                      expressive as our logo, which uses color and design to convey our personality, offerings,    monochromatic brandmark without the wordmark.
                                      and ethos.

                                      Use it sparingly, and only when absolutely necessary.
```

## Page 023 - Logo

**Visual description:** Logo hierarchy visual: primary, secondary, tertiary brandmark, and wordmark.

```text
Logo

hierarchy
                                          Primary




This is our priority hierarchy for logo
use in all communications. Always
start with the primary logo — and         Secondary
only move to subsequent versions if
the previous logo can’t be used.



                                                      BRAND MARK   Wordmark




                                          Tertiary
```

## Page 024 - Clear space

**Visual description:** Clear-space diagram for the full logo using the height and width of one v.

```text
Clear space
Clear space provides us with necessary breathing room for our wordmark. The more space you give it, the greater impact it
can have. Appropriate spacing prevents the mark from getting crowded by images, text, or other graphics that compromise its
impact and visibility.



At a minimum, the clear space on the top, bottom, left and right of the full logo should equal the height and width of one “v.”
```

## Page 025 - Clear space

**Visual description:** Clear-space diagrams for wordmark and brandmark, including social-avatar exception note.

```text
Clear space
Clear space provides us with necessary
breathing room for our wordmark. The
more space you give it, the greater
impact it can have. Appropriate spacing
prevents the mark from getting crowded
by images, text, or other graphics that
compromise its impact and visibility.



At a minimum, the clear space on the
top, bottom, left, and right of the
wordmark should equal the height and       Exceptions

                                           Social media avatars and profile images do not

width of one "v."

                       always need to follow these rules, but the logo
                                           should never feel cramped.




To optically center the brandmark, the
height above should be the height of one
brandmark, the left and right should be
half the size of one brandmark, and the
bottom should be the height of the lower
full triangle within the brandmark.
```

## Page 026 - Size and scale

**Visual description:** Size and scale examples for logo reduction.

```text
Size and scale
The wordmark and brandmark are

designed to scale to small sizes while

maintaining readability both on

screen and in print.





Minimum sizes


Screen: 18 pixels in height

Print: 0.125 inches in height
```

## Page 027 - vividseats 12h        vividseats

**Visual description:** Logo applications montage across social, push, watch, out-of-home, app icon, and web address contexts.

```text
vividseats 12h        vividseats

                                  vividseats

                                                                                         vividseats
                 Get Lakers tickets now.

                                                                         This is your sign ✨

                 Buy tickets, earn rewards.                              Harry Styles tickets
                                                                         won’t stay golden
                                                                         forever. Get tickets

                                                                         and earn rewards

                                                                         in the app now.




                          1:47



                                                                                                         vividseat
                       FaceTime    Calendar     Photos     Vivid Seats




                                                                                                      www.vivid
                        Health      Wallet     Reminders      Mail




                       Podcasts     News       Weather       ESPN
```

## Page 028 - Logo don’ts

**Visual description:** Logo do-not examples with red slashes over altered marks.

```text
Logo don’ts
The Vivid Seats wordmark
and brandmark should never
be altered.




Here are some examples of
what not to do.
                             DON'T
                                   DON'T
                                                    DON'T

                             Use the brandmark in different angles.   Recolor the brandmark with colors outside our palette

   Split the wordmark





                             DON'T
                                   DON'T
                                                    DON'T

                             Stretch or distort the wordmark
         Tilt or displace the wordmark and/or the logo
            Use initials for the wordmark
```

## Page 029 - Rewards

**Visual description:** Rewards logo lockup examples, centered and left justified.

```text
Rewards
Our rewards lockup is typically provided as artwork. It should not be altered. When placing our logo next the
rewards lockup, make sure there's the right amount of space.




C EN TER ED                                                      L EF T J U STI F I ED
```

## Page 030 - Vividcheers

**Visual description:** Vividcheers type treatment examples in light and dark mode.

```text
Vividcheers
The Vividcheers type treatment should always be paired with or near our Vivid Seats logo.

It should never stand alone externally.




When we place our logo next to the Vividcheers logo, make sure there's the right amount of space, using
logo or brandmark spacing as a minimum length. But please feel free to add space to make the
composition feel thoughtful and balanced.
```

## Page 031 - Internal logos

**Visual description:** Internal logo examples for vivid tech, vivid cares, vivid cheers, vivid cleats, vivid social, vivid pride.

```text
Internal logos
The locked-up type treatments help
ERGs establish identity consistent   tech
with the Vivid Seats brand. These
are provided as artwork. It should
not be altered. These are the only
                                     cares
                                     cheers
options. The treatments for
internal use only.



All internal locked-up type
treatments should only be indigo,
                                     cleats
lowercase, and GT Medium.



Need an ERG type treatment
lockup? Contact the Creative
Marketing team.
```

## Page 032 - Partnership lockup

**Visual description:** Partnership lockup spacing diagrams with partner logo placeholders.

```text
Partnership lockup
When we place our logo next to a
partner's logo, make sure there's
the right amount of space, using
logo or brandmark spacing as a
minimum length. But please feel
free to add space to make the                    Partner logo
composition feel thoughtful and
balanced.



When you provide our logo to a
partner for use, highlight the
importance of prioritizing our full
color logo, as the combination of
our brandmark and wordmark is         Partner

                                       logo
key to representing our brand.
```

## Page 033 - Designation lockup

**Visual description:** Designation lockup examples for Official Ticketing Partner and Official Fan Experience Partner.

```text
Designation lockup
This is our primary lockup for our designation. Please follow the rules below for designation:

   The designation should always be below our logotype

   The designation should be in GT Walsheim Medium in title casing or GT Walsheim Bold in all caps

   It is typically provided as artwork and should not be altered




           Official Ticketing Partner of                                  Official Fan Experience Partner
```

## Page 034 - typography

**Visual description:** Section divider: concert photography with oversized typography type.

```text
typography
```

## Page 035 - GT

**Visual description:** GT Walsheim section page with large type treatment.

```text
GT
Walsheim
```

## Page 036 - Typography

**Visual description:** Typeface specimen for GT Walsheim weights and character set.

```text
Typography
Our brand typeface is GT Walsheim. It is celebratory, human, friendly, and approachable.




  Black
          ABCDEFGHIJKLMNOPQRSTUVWXYZ
                             U l t ra b old
                                                                                   ABCDEFGHIJKLMNOPQRSTUVWXYZ

          abcdefghijklmnopqrstuvwxyz
                                              abcdefghijklmnopqrstuvwxyz

          1234567890!?&%@#$€+=–                                                    1234567890!?&%@#$€+=–
   Bold   ABCDEFGHIJKLMNOPQRSTUVWXYZ
                              M ed i u m      ABCDEFGHIJKLMNOPQRSTUVWXYZ

          abcdefghijklmnopqrstuvwxyz
                                              abcdefghijklmnopqrstuvwxyz

          1234567890!?&%@#$€+=–                                                    1234567890!?&%@#$€+=–
Regular
          ABCDEFGHIJKLMNOPQRSTUVWXYZ
                                   Li g ht    ABCDEFGHIJKLMNOPQRSTUVWXYZ

          abcdefghijklmnopqrstuvwxyz
                                              abcdefghijklmnopqrstuvwxyz

          1234567890!?&%@#$€+=–                                                    1234567890!?&%@#$€+=–
```

## Page 037 - Type hierarchy

**Visual description:** Type hierarchy chart — replaced with current design-system √φ scale. The 2026 brand book originally showed a four-row headline/subhead/body/footnote chart with point-size guidance; that chart has been superseded by the v2.0 type system (see Section 4 for full reference).

```text
Type hierarchy
We apply GT Walsheim across a single mathematically derived scale —
the √φ scale (r ≈ 1.27202, anchored at 16px) — with 13 named roles.
Every role is a token. Nothing is hardcoded.

Brand Expression zone (steps +4 to +8, Black 900 only):

  arena       110px   --t-arena       Graphic / iconic only
  stage        86px   --t-stage       Brand expression · event scale
  campaign     68px   --t-campaign    Brand expression
  billboard    53px   --t-billboard   Large display · key art headline
  display      42px   --t-display     Campaign headline · hero

Product UI zone (steps -2 to +3, role-bound weight):

  prime        33px   --t-prime       Bold 700 — primary heading / H1
  title        26px   --t-title       Bold 700 — page / feature title
  heading      20px   --t-heading     Medium 500 — section / card title
  subhead      18px   --t-subhead     Medium 500 — card subtitle / lead-in
  body         16px   --t-body        Regular 400 — default paragraph (scale anchor)
  minor        14px   --t-minor       Regular 400 — secondary body / meta
  detail       12px   --t-detail      Regular 400 — overline / tag / minor pill
  nano         10px   --t-nano        Regular 400 — legal / notification numbers

Primary weight is the minimum weight valid for each role's zone.
Heavier variants are explicit: --t-{role}-w-{med|bold|blk}.

Marketing creative reaching for the legacy 70–80 pt headline range
should use --t-stage (86px) or --t-campaign (68px) — both Black 900,
both Brand Expression zone — instead of point-size targets.
```

## Page 038 - Line spacing

**Visual description:** Line-spacing examples — replaced with current design-system integer-leading values. The 2026 brand book originally showed 108% / 100% / 130% leading; the v2.0 type system uses role-bound, integer-rounded line heights (rounded to the nearest pixel at the role's native size).

```text
Line spacing
Leading is encoded per role as --t-{role}-lh (unitless), tuned so that
line × font-size resolves to an integer pixel value — clean baselines,
no fractional leading.

  arena       1.0545   →  116px @ 110px
  stage       1.0698   →   92px @  86px
  campaign    1.0882   →   74px @  68px
  billboard   1.1132   →   59px @  53px
  display     1.1429   →   48px @  42px

  prime       1.2121   →   40px @  33px
  title       1.2692   →   33px @  26px
  heading     1.3500   →   27px @  20px
  subhead     1.3889   →   25px @  18px
  body        1.4375   →   23px @  16px
  minor       1.5714   →   22px @  14px
  detail      1.6667   →   20px @  12px
  nano        1.6000   →   16px @  10px

When type is set in all-caps, switch to the caps-lh token —
--t-{role}-caps-lh — which is φ-compressed (Δ −2 to −3px). The caps
variant tightens vertical rhythm so caps don't crowd descenders that
no longer exist.

Never override leading with hard pixel values; use the tokens.
```

## Page 039 - Letter spacing

**Visual description:** Letter-spacing examples — replaced with current design-system formulas. The 2026 brand book originally said "0 kerning, no tracking" for sentence case; the v2.0 system uses small, mathematically derived offsets so that GT Walsheim looks optically even at every size.

```text
Letter spacing
LS is formula-derived per role and per weight. Use the token,
don't eyeball it.

UI zone (steps ≤ +3):
  ls = −0.042 × ln(fs / 16)
  → tighter at large sizes, looser at small sizes

Display / Brand zone (steps +4 to +8):
  ls = −0.005 × (step + 1)
  → linear, step-number-based

Weight variants carry counter-compression offsets:
  Regular 400  --t-{role}-ls          (base)
  Medium  500  --t-{role}-ls-med      (+0.005em from reg)
  Bold    700  --t-{role}-ls-bold     (+0.012em from reg)
  Black   900  --t-{role}-ls-blk      (+0.020em from reg)

All-caps tracking is a separate token: --t-{role}-caps-ls.
  Nano / Detail / Minor:  ls + 0.040 × φ^|step|   (φ-exponential)
  Body and up:            ls + 0.040em             (flat offset)

Sentence-case body copy uses --t-body-ls only — never add manual
tracking. CTA labels use --t-minor-ls-med (Minor at Medium 500).
```

## Page 040 - Casing

**Visual description:** Casing page — current design-system rules. Sentence case is the dominant mode; all-caps is a token-driven variant; title case is reserved for CTAs and the tagline.

```text
Casing

Sentence case
  Default for headlines, subheads, body copy, and disclaimers.
  Use base --t-{role}-ls (no caps tokens). No additional tracking.
  Example: "Grab Lady Gaga tickets before they're gaga-gone."

All lower case
  Permitted only in branded contexts — brand-book section dividers,
  key art, and select marketing creative shown in the source pages.
  Use the standard role tokens; case is a content decision.

All caps
  Opt-in variant via the caps token trio:
    text-transform: var(--t-{role}-caps-tt);   /* uppercase */
    letter-spacing: var(--t-{role}-caps-ls);
    line-height:    var(--t-{role}-caps-lh);
  Caps LS is mathematically derived — never hand-track to "20 tracking"
  or "10%". The tokens carry the φ-derived offsets.
  Use Black 900 or Bold 700 only at display sizes when in caps.

Title case
  Reserved for two surfaces:
    - CTA labels (every button, every size — see Section 4 / Buttons)
    - The tagline: "The Most Rewarding Ticket Company"
  Title case is a content rule, not a styling rule — apply at the
  copy level. The button label still uses --t-minor-w-med tokens.
```

## Page 041 - Type

**Visual description:** Type hierarchy example using Lady Gaga key art and a Get Tickets button.

```text
Type

hierarchy

examples
             OVErLINE                       LITTLE MONSTERS ASSEMBLE

                                        See gaga live
             GT Walsheim Bold


             HEADLINE
             GT Walsheim Bold


             Subhead               Grab Lady Gaga tickets before they’re gaga-gone.
             GT Walsheim Regular


             CTA                                      Get Tickets
             GT Walsheim Medium
```

## Page 042 - on

**Visual description:** Typography application montage across promotional, app, and ticket-detail contexts.

```text
on
                                                               Offer Lasts More   D   ays!




sale
                                                                               9:41

                                                                                                                                                                         CHI        vs   CLE
                                                                                                                                                              Cleveland Guardians at

                                                                                                                                                              Chicago Cubs
                                                                                                                                                              Sun Mar 1 • 1:05 PM
                                                                                                                                                              Sloan Park, Mesa AZ
  Sabrina Carpenter
  Wed Mar 5 • 10:30 AM
  Soldier Field, Chicago, IL
                     10.0 Fantastic




This

Week
                                The Most Rewarding Ticket Company

JAN                           When the
                                                                               Skip              9:41
                                                                                                       Allow Notifications




07                            Chiefs win,

                              you win too.
                               Tailgate, touchdown, and the
                               lowest prices on tickets? Now add

Tue
                                                                                                           You got the lowest price.

                                                                                                                                                        Buy tickets.

                               rewards to every game day.
                                                                                             Grandstand
                                                                                             Section           Row 32
                                                                                                           Row•32
                                                                                                     319 • 429
                                                                                                                                                                                               Get Tickets
                                              Start Earning
                                                                                             $26eaea
                                                                                             $66
                                                                                                  Buy Now, Pay Later Learn
                                                                                                                                       10.0 Fantastic   Earn rewards.
                                                                                                                     Learn More
                                                                                                                           More
```

## Page 043 - Button specs

**Visual description:** Button specs — current design-system rules. The 4px corner radius is preserved from the brand book; all type, spacing, and color values are now token-driven.

```text
Button specs
Brand rules that apply to every button in the system (Primary, Secondary,
Tertiary, Destructive, Ghost, Icon, FAB). Full component spec lives in
components-buttons.md.

  Centered text
  Title case for the label (every button, every size)
  Padding in 8px increments — snaps to the 8-px grid
  Icons left of copy, 20×20 viewBox, currentColor
  Corner radius = 4px, every size  →  var(--vs-radius-xs)

Label type (all variants):
  font-size:      var(--t-minor-size)      /* 14px */
  line-height:    var(--t-minor-lh)        /* 1.5714 */
  letter-spacing: var(--t-minor-ls-med)    /* counter-compressed for Med */
  font-weight:    var(--t-minor-w-med)     /* Medium 500 */

Fill rule: solid colors only — never gradients on button fills,
overlays, or hover spotlights. (Gradients are accents — see Section 5.)

Primary CTA color: Cobalt 450 #1C6CDC  →  var(--vs-color-primary)
  • Hover, focus-visible, active states resolved through state tokens.
  • Magenta is brand/secondary expression, not the product CTA fill.
```

## Page 044 - Button

**Visual description:** Button options — Primary, Secondary, and Link buttons retained from the brand book; the full product system additionally defines Tertiary, Destructive, Ghost, Icon, and FAB. See components-buttons.md for color, state, and dimension tokens for each.

```text
Button options
Brand-book variants:

  Primary buttons
    Reserved for the main call to action on a surface.
    Fill: Cobalt 450 #1C6CDC (var(--vs-color-primary)).
    Text: white on Cobalt; Title Case.

  Secondary buttons
    Support additional actions adjacent to a primary CTA.
    Outlined or muted fill per surface (see component spec).

  Link buttons
    Tertiary tier — used at the end of a text block or in
    contexts requiring minimal focus.
    Underline + Cobalt 450 on interactive states only
    (chrome-level wayfinding uses hover-reveal, not persistent
    underlines).

Product system additions (in components-buttons.md):
  Tertiary · Destructive · Ghost · Icon · FAB

Every variant on every background uses the same:
  • 4px corner radius
  • 8px-increment padding
  • Minor-Medium label tokens
  • Solid fills
```

## Page 045 - Button don’ts

**Visual description:** Button do-not list — preserved from the brand book and aligned with the design-system component spec. Every "don't" maps to a constraint enforceable via tokens.

```text
Button don’ts

  DON'T  Use all caps for button labels.
         Use Title Case — Minor at Medium 500.

  DON'T  Track out the letters.
         Letter-spacing is encoded in --t-minor-ls-med. Don't add
         manual tracking to "feel like" a button.

  DON'T  Use a different typeface.
         GT Walsheim only. font-family: var(--t-family).

  DON'T  Justify the copy other than centered.
         Labels are centered. Left/right alignment breaks rhythm
         and target-size symmetry.

  DON'T  Use a background color outside the primary palette.
         Fills reference --vs-color-* tokens — no raw hex.
         Primary CTA fill is Cobalt 450 (var(--vs-color-primary)).

  DON'T  Stretch the button's width or height.
         Padding is 8px increments; height is locked by the size
         variant (sm / md / lg in components-buttons.md). Don't
         stretch to fill a column.

  DON'T  Use two lines of copy in one button.
         Single line, 4–5 words max. If the label can't fit on
         one line, the label is too long — rewrite it.
```

## Page 046 - Badging

**Visual description:** Badging overview — preserved from the brand book. Examples retained: In Your Area, Deals Available, Add To Faves. The full system (five families × multiple variants × state matrix) lives in `components-badges.md` (web package; app equivalent: `components-tags-chips.md`).

```text
Badging
Badges help fans make faster, better decisions by highlighting
what matters most: value, scarcity, savings, rewards, exclusivity,
popularity, and categories.

Examples:
  📍 In Your Area
  💰 Deals Available
  ❤️ Add To Faves

The design-system badge primitive supports five families:

  Status    Generic state (Newly Released, Sold Out, etc.)
  Category  Genre / topic chips (Sports, Concert, Theater)
  Price     Money signals (From $XX, Price Drop, $X Off)
  Reward    Trust + value (Buyer Guarantee, Lowest Price Guarantee)
  Urgency   Time / scarcity (Selling Fast, 99 Tickets Left)

All five families share the same type, shape, and stroke rules
(see Page 050).
```

## Page 047 - 🤸 Gymnastics         🏒 Hockey    🏇🏻 Horse Racing    Adult Contemporary   Alternative   🤘 H

**Visual description:** Badge/chip wall showing categories with emoji and selected states.

```text
🤸 Gymnastics         🏒 Hockey    🏇🏻 Horse Racing    Adult Contemporary   Alternative   🤘 Hard Rock       🇰🇷 K-pop     💃 La
🥍Lacrosse       ⚾ Minor League Baseball
                                  🤠 Country & Folk 🪩 Dance/Electronica 🎪 Music Festivals New Age 💥
⚾ MLB ⚽ MLS Motorsports 🤘 Hard Rock 🇰🇷 K-pop           💃 Latin Music 🏉 Rugby ⛸️ Skating ⚽ Soccer
🏎️ NASCAR Racing      🏀 NBA 🏒 NHL 🏌️PGA Racing 🤠 Rodeo 🤸 Gymnastics 🏒 Hockey 🏇🏻 Horse Racin
🏀 NCAA Basketball 🏈 NCAA Football 🎷Blues & Jazz 🏙️ City 🏛️ Classical     🎸 Rock 🗺️ World Music 🥍
🏀 NCAA Women’s Basketball 🏈 NFL 🥎 Softball 🎾 Tennis 🏐 Volleyball 🎷Blues & Jazz 🏙️ City 🏛️ Classic
🏒 NHL        🏌️PGA     Racing    🤠 Rodeo      🎷 Blues & Jazz 🏙️ City 🏛️ Classical      🏀 WNBA        🤼‍♂️ Wrestling   WWE
🏉 Rugby       ⛸️ Skating    ⚽ Soccer       🤘 Hard Rock      🇰🇷 K-pop 💃 Latin Music     🤸 Gymnastics        🏒 Hockey     🏇🏻
🥎 Softball     🎾 Tennis              R&B 🎤 Rap & Hip Hop 🇬🇳 Reggae 🥍Lacrosse ⚾ Minor League Baseba
                            🏐 Volleyball     🎙️

🏀 WNBA 🤼‍♂️ Wrestling WWE       🏎️ NASCAR Racing 🤠 Country & Folk 🪩 Dance/Electronica 🏎️ NASCAR Racin
🏈 XFL Football Other Sports 🎷Blues & Jazz 🏙️ City 🏛️ Classical 🏀 WNBA 🤼‍♂️ Wrestling WWE 🏌️PGA
```

## Page 048 - Badging types

**Visual description:** Badging type examples — preserved from the brand book. Four content patterns (Text Only, Icon + Text, Emoji + Text, Numbers/Prices); the design-system component spec encodes them as `content` slots on a single Badge primitive.

```text
Badging types
Badges are short callouts that pack a single signal — value, urgency,
status, or category — into a pill or rect. The Badge primitive accepts
four content patterns:

  Text only           Numbers / prices
  Icon + text         Emoji + text

Rules (apply to every variant):
  • Centered, Title Case when applicable
  • Copy length: 4–5 short words max
  • Must contain text — and an accompanying icon or emoji unless
    the badge is pure-text by design (e.g. price chips)

Examples:

  TEXT ONLY                  ICON + TEXT
  Monday Night Football       Deals Available
  Top Matchup                 99 Tickets Left
  Delivered                   Newly Released
  Division Rivalry            Parking

  EMOJI + TEXT               NUMBERS / PRICES
  🔥 Selling Fast            $57  →  $49
  💰 Deals Available         From $340
  🔥 99 Tickets Left
  👀 20 Fans Viewed
  ⚾ Sports

Type tokens (every badge, every family):
  font-size:       var(--t-detail-size)        /* 12px */
  text-transform:  var(--t-detail-caps-tt)     /* uppercase, where caps applies */
  letter-spacing:  var(--t-detail-caps-ls)     /* φ-derived */
  line-height:     var(--t-detail-caps-lh)     /* φ-compressed */
  font-weight:     var(--t-detail-w-bold)      /* Bold 700 — most badge families */
```

## Page 049 - Badging: icon vs. emoji

**Visual description:** Guidance comparing emoji badges versus iconography badges. Decision rule is unchanged from the brand book; the design system enforces it via the icon library (`icons.md`) and component-level content slots.

```text
Badging: icon vs. emoji
Use Iconography when the message is functional, permanent, or
product-driven — icons are controlled, consistent, platform-agnostic.
Use Emojis for excitement and urgency — emojis carry energy, not
system meaning.

  EMOJIS — best for                  ICONOGRAPHY — best for

  Limited-time promotions             Rewards / value
    💰 Deals Available                  Lowest Price Guarantee
                                        Credit Earned
  Urgency
    🔥 Selling Fast                   Verification / trust signals
    👀 20 Fans Viewed                   Buyer Guarantee
                                        Concierge Service
  Categories
    ⚾ Sports                          Price
    🎭 Theater                          Recent Price Drop
    🎤 Concert
                                      Ticket attributes
  Seasonal / cultural moments           Newly Released
    🩷 Valentine's Day Deal             Parking
    🏈 NFL Schedule Release
                                      Ongoing product features /
  Social-style marketing callouts     system labels
    🏆 Can't Miss Games                 Back to Map
    📣 Just Announced

Why emojis: energy and emotional pull. Ideal for discovery and
marketing moments. Not for system meaning.

Why iconography: controlled, consistent, platform-agnostic.
Reinforces brand polish, legitimacy, and usability. The full icon
set lives in icons.md (20×20 viewBox, currentColor, named per
the iconography spec).
```

## Page 050 - Badging specs

**Visual description:** Badging specs — current design-system rules. The 10%-of-pill-height stroke and same-family gradient stroke are preserved from the brand book; fill and text use the `--vs-color-*` token system with functional-pairing rules.

```text
Badging specs

SHAPE                                STROKE WIDTH
  Pill   var(--vs-radius-full)        10% of pill height
         (9999 — most badge variants)   At 20px pill → 2px stroke
  Rect   var(--vs-radius-2xs)          At 24px pill → ~2.4px stroke
         (4px — ticket-listing rails)

STROKE GRADIENT
  Permitted within a single brand-color family — e.g. Teal 200 → Teal
  600. Never two-family or off-palette gradient strokes. Gradients
  remain accents (Section 5); badge fills are still solid.

FILL AND TEXT COLOR
  Use functional pairing — fill and text reference --vs-color-*
  tokens per the family's role. No raw hex in badge CSS.
    Example (Teal accent badge):
      fill:   var(--vs-teal-200)
      stroke: linear-gradient(var(--vs-teal-200),
                              var(--vs-teal-600))
      text:   var(--vs-teal-600)

  Family-specific color mappings (Reward, Urgency, Price, Category,
  Status) are encoded in components-badges.md (web package; app:
  components-tags-chips.md, app package). Never invent a local
  fill/text pairing — reference the spec.

TYPE
  See Page 048. Detail (12px) with bold + caps tokens for most
  families. Some families (Price) use mixed weight per the spec.
```

## Page 051 - lines. Truncate with elipsis if mor                                                  Lady

**Visual description:** Badging/application montage across social, product cards, emails, tickets, and sell-your-tickets creative.

```text
                                                                          lines. Truncate with elipsis if mor                                                  Lady
                                                                          e... Sep 18 • 7:30 PM
                                                                          Mon                                        Queen Bey is back                         Mon Sep 18 • 7:30 PM
                                                                          Venue Name                                                                           Allstate
                                                                                                                      Get Tickets
                                                                           From $100   Event Tagging                                                             From $100        Event Tagging

                                                                                                                                                                             N
@Bills_Mafia_002
                                                                                                                                                                        JA

                                                                                                                                                                                                                99 Tickets Left
                                                                                                        Favorites Near You                                  See All
                                                                                                                                                                    07
                                                                                                                                                                        Tue                                  New York Jets at


                                                           bought
                                                  Sza                                                     Sza
                                                                                                                                                                                                             Chicago Bears


                                                        bills tickets,

                                                                                                                     Wed Feb 22 • 8:00 PM                                    Wed Feb 22 • 8:00 PM
                                                                                                                                                                                                             7:30 PM
                                                                                                                     United Center, Chicago, IL                              United Center, Chicago, IL
                                                                                                                      From $100                                                  From $100   Event Tagging   Soldier Field

                                                        earned epic
                                                 Lizzo                                                   Lizzo
                                                                                                                                                                                                             Find Tickets


                                                         rewards.
                                                                                                                     Fri Dec 30 • 8:00 PM                                    Fri Dec 30 • 8:00 PM
                                                                                                                     United Center, Chicago, IL                              United Center, Chicago, IL
                                                                                                                      From $100     Event Tagging                                From $100   Event Tagging
                                                                                                          Shop           My Tickets          Play            Profile


                                                                                                                     Chicago Bulls                                           Chicago Bulls
                                                                                                                     Sat Jan 7 • + 21 Dates                                  Sat Jan 7 • +21 Dates
                                                                                                                     Soldier Field, Chicago, IL                              Soldier Field, Chicago, IL
                                                                                                                      From $100      Event Tagging                               From $100   Event Tagging




                                                                                                        Continue Shopping                                   See All
       3 Tickets                           Processing

      DEC    Chicago Bears @ Green Bay Packers
      16     6:00 pm • Lambeau Field
      Thu          UPS Basic Delivery




                                                                Sat     💰 Deals Available              🔥 99 Tickets Left
                                                                                                        Production Name can be           Production Name can be
                                                               Nov 19   Olivia Rodrigo                  up to 2 lines. Truncatwi   e     up to 2 lines. Truncatwi   e
                                                               1:00PM   United Center • Chicago,    IL
                                                                                            Venue Name
                                                                                                        th elSiep
                                                                                                        Mon    psis
                                                                                                                  18 i•f7:30
                                                                                                                         morePM...       th elSiep
                                                                                                                                         Mon    psis
                                                                                                                                         Venue Name
                                                                                                                                                          more
                                                                                                                                                   18 i•f7:30 PM...

                                                                                                         From $100                          From $100
                                                                                                         Event Tagging                      Event Tagging

     Sec                   Row                   Seat
     309                    3                     11

      Get Directions                    Contact Us
```

## Page 052 - color

**Visual description:** Section divider: event activation photo with oversized color type.

```text
color
```

## Page 053 - Primary colors

```text
Primary colors

Vivid is baked into our DNA.





It’s in our name, and we intend to fully live it.





Vivid colors are an expression of our passion for live

events: the lights, the palpable energy, the total thrill of

being out there.





Our color palette is extensive enough to be accessible

and adaptable, but requires a few guardrails to ensure

we’re not saying too much at once. Our color system is

set up to help you create impactful, vivid combinations.
```

## Page 054 - Cobalt

**Visual description:** Primary color bars for Cobalt 600, Blue 600, Teal 400, Indigo 400, and Dark Navy, with Pantone, Hex, RGB, and CMYK.

```text
 Cobalt
                         Blue
                 Teal
                Indigo
                 Dark Navy





                     primary colors
 600                             600                   400                  400




+ Broadcast
   Typography
 Pantone 2388 C

 Hex #0951B6

 RGB 9, 81, 182

 CMYK 93, 75, 0, 0
                                  Pantone 640 C

                                  Hex #0983B6

                                  RGB 9, 131, 182

                                  CMYK 84, 39, 11, 0
                                                        Pantone 2397 C

                                                        Hex #13BDC3

                                                        RGB 19, 189, 195

                                                        CMYK 71, 0, 27, 0
                                                                             Pantone2725
                                                                            Pantone
                                                                             Hex#5
                                                                            Hex
                                                                             RGB93,
                                                                            RGB
                                                                             CMYK74,
                                                                            CMYK
                                                                                     282 C

                                                                                 #04092C

                                                                                  D50CB

                                                                                 4, 80,
                                                                                         C



                                                                                    9, 44

                                                                                         203

                                                                                        86,
                                                                                    92,74,   0 67
                                                                                           0,50,
                                                                                                     Pantone
                                                                                                    Pantone
                                                                                                    Hex
                                                                                                     Hex
                                                                                                    RGB
                                                                                                     RGB
                                                                                                    CMYK
                                                                                                     CMYK
                                                                                                              282
                                                                                                            282
                                                                                                        #04092C

                                                                                                                C
 C

                                                                                                         #04092C

                                                                                                              44
44

                                                                                                           9, 9,
                                                                                                        4, 4,
                                                                                                                       6767
                                                                                                                   50,50,
                                                                                                               86,86,
                                                                                                          92,92,
```

## Page 055 - Secondary palette

**Visual description:** Full secondary palette matrix across Indigo, Cobalt, Blue, Teal, Green, Lime, Yellow, Orange, Red, Magenta, and Neutrals.

```text
Secondary palette
                                             Indigo                  Cobalt                Blue                 Teal                 Green                  Lime                   Yellow               Orange                Red                     Magenta                Neutrals
Secondary colors are to be
used with restraint. They
can be used within                           Hex #F2F0FF
            Hex #D6E6FD
          Hex #D9F2FC
         Hex #DAFAFB
         Hex #E6FFED
           Hex #F3F7DE
           Hex #FFF9D6
         Hex #FFF5F0
          Hex #FEECEC
            Hex #FBE5F3


                                Thin: 100    RGB 242, 240, 255
      RGB 214, 230, 253
    RGB 217, 242, 252
   RGB 218, 250, 251
   RGB 230, 255, 237
     RGB 243, 247, 222
     RGB 255, 249, 214
   RGB 255, 245, 240
    RGB 254, 236, 236
      RGB 251, 229, 243
     Hex #EFEFF6




photography, illustrations,
                                             CMYK 3, 4, 0, 0         CMYK 14, 5, 0, 0      CMYK 13, 0, 1, 0     CMYK 12, 0, 3, 0     CMYK 8, 0, 9, 0        CMYK 4, 0, 15, 0       CMYK 0, 1, 18, 0     CMYK 0, 4, 3, 0       CMYK 0, 8, 3, 0         CMYK 1, 12, 0, 0       RGB 239, 239, 246

                                                                                                                                                                                                                                                                             CMYK 4, 4, 0, 0




partnerships, badging within
the product, or as text play.   Light: 200
                                             Hex #D9D6FD

                                             RGB 217, 214, 253

                                             CMYK 12, 14, 0, 0
                                                                     Hex #AFCEFB

                                                                     RGB 175, 206, 251

                                                                     CMYK 28, 12, 0, 0
                                                                                           Hex #B3E4F9

                                                                                           RGB 179, 228, 249

                                                                                           CMYK 27, 0, 0, 0
                                                                                                                Hex #B5F5F8

                                                                                                                RGB 181, 245, 248

                                                                                                                CMYK 25, 0, 6, 0
                                                                                                                                     Hex #BEF2CD

                                                                                                                                     RGB 190, 242, 205

                                                                                                                                     CMYK 24, 0, 26, 0
                                                                                                                                                            Hex #E8EF9F

                                                                                                                                                            RGB 232, 239, 159

                                                                                                                                                            CMYK 11, 0, 47, 0
                                                                                                                                                                                   Hex #FFF099

                                                                                                                                                                                   RGB 255, 240, 153

                                                                                                                                                                                   CMYK 1, 2, 49, 0
                                                                                                                                                                                                        Hex #FFD5C0

                                                                                                                                                                                                        RGB 255, 213, 192

                                                                                                                                                                                                        CMYK 0, 19, 21, 0
                                                                                                                                                                                                                              Hex #FFB1BA

                                                                                                                                                                                                                              RGB 255, 177, 186

                                                                                                                                                                                                                              CMYK 0, 38, 13, 0
                                                                                                                                                                                                                                                      Hex #F7B4DF

                                                                                                                                                                                                                                                      RGB 247, 180, 223

                                                                                                                                                                                                                                                      CMYK 3, 35, 0, 0

                                                                                                                                                                                                                                                                             Hex #D3D3DC

                                                                                                                                                                                                                                                                             RGB 211, 211, 220

                                                                                                                                                                                                                                                                             CMYK 16, 13, 7, 0




                                             Hex #A69FE2
            Hex #75AAF6
          Hex #7AD0F5
         Hex #78E4E8
         Hex #85E8A1
           Hex #C4D75D
           Hex #FFE75C
         Hex #FEA071
          Hex #FF7079
            Hex #E07BBD


                                Soft: 300    RGB 166, 159, 226
      RGB 117, 170, 246
    RGB 122, 208, 245
   RGB 120, 228, 232
   RGB 133, 232, 161
     RGB 196, 215, 93
      RGB 255, 231, 92
    RGB 254, 160, 113
    RGB 255, 112, 121
      RGB 224, 123, 189


                                             CMYK 34, 36, 0, 0       CMYK 50, 25, 0, 0     CMYK 46, 1, 0, 0     CMYK 44, 0, 14, 0    CMYK 44, 0, 51, 0      CMYK 27, 2, 80, 0      CMYK 2, 5, 76, 0     CMYK 0, 45, 57, 0     CMYK 0, 71, 39, 0       CMYK 11, 63, 0, 0




                                                                                                                                                                                                                                                                             Hex #A0A2B3

                                                                                                                                                                                                                                                                             RGB 160, 162, 179

                                                                                                                                                                                                                                                                             CMYK 39, 32, 20, 0




                                                                                                                                                                                                                                                                             Hex #717488

                                                                                                                                                                                                                                                                             RGB 113, 116, 136

                                                                                                                                                                                                                                                                             CMYK 60, 51, 33, 7

                                             Pantone 2725 C
         Pantone 2727 C
       Pantone 298 C
       Pantone 2397 C
      Pantone 2256 C
        Pantone 2292 C
        Pantone 115 C
       Pantone 2024 C
       Pantone Warm Red C
     Pantone 240 C

                                                                     Hex #277CF4
          Hex #27B2EF
         Hex #13BDC3
         Hex #4AC76D
           Hex #94BE24
           Hex #FCD72D
         Hex #FE894E
          Hex #F93C3A
            Hex #CE3197

                                Vivid: 400
                                             Hex #5D50CB

                                             RGB 93, 80, 203
        RGB 39, 124, 244
     RGB 39, 178, 239
    RGB 19, 189, 195
    RGB 74, 199, 109
      RGB 148, 190, 36
      RGB 252, 215, 45
    RGB 254, 137, 78
     RGB 249, 60, 58
        RGB 206, 49, 151

                                             CMYK 74, 74, 0, 0       CMYK 76, 52, 0, 0     CMYK 67, 12, 0, 0    CMYK 71, 0, 27, 0    CMYK 66, 0, 78, 0      CMYK 48, 6, 100, 0     CMYK 2, 12, 92, 0    CMYK 0, 57, 74, 0     CMYK 0, 90, 79, 2       CMYK 16, 93, 0, 0




                                                                                                                                                                                                                                                                             Hex #474B5E

                                                                                                                                                                                                                                                                             RGB 71, 75, 94

                                                                                                                                                                                                                                                                             CMYK 74, 66, 44, 28
                                             Hex #312784
            Hex #0951B6
          Hex #0983B6
         Hex #1C94A5
         Hex #19AA61
           Hex #62A10A
           Hex #FFC000
         Hex #F76E27
          Hex #DC1818
            Hex #8F1564

                                Deep: 600    RGB 49, 39, 132
        RGB 9, 81, 182
       RGB 9, 131, 182
     RGB 28, 148, 165
    RGB 25, 170, 97
       RGB 98, 161, 10
       RGB 255, 192, 0
     RGB 247, 110, 39
     RGB 220, 24, 24
        RGB 143, 21, 100

                                             CMYK 99, 100, 12, 3     CMYK 93, 75, 0, 0     CMYK 84, 39, 11, 0   CMYK 80, 25, 32, 1   CMYK 80, 5, 85, 0      CMYK 67, 15, 100, 2    CMYK 0, 26, 100, 0   CMYK 0, 71, 94, 0     CMYK 7, 100, 100, 1     CMYK 44, 100, 31, 11




                                                                                                                                                                                                                                                                             Hex #04092C

                                             Hex #211A58
            Hex #003B90
          Hex #095888
         Hex #086E88
         Hex #008442
           Hex #2D6D1B
           Hex #E8A93A
         Hex #D54700
          Hex # 9D0706
           Hex #440C36

                                Dark: 800
                                                                                                                                                                                                                                                                             RGB 4, 9, 44

                                             RGB 33, 26, 88
         RGB 0, 59, 144
       RGB 9, 88, 136
      RGB 8, 110, 136
     RGB 0, 132, 66
        RGB 45, 109, 27
       RGB 232, 169, 58
    RGB 213, 71, 0
       RGB 157, 7, 6
          RGB 68, 12, 54

                                                                                                                                                                                                                                                                             CMYK 92, 86, 50, 67
                                             CMYK 100, 100, 33, 28   CMYK 100, 88, 13, 2   CMYK 96, 67, 24, 7   CMYK 90, 47, 34, 8   CMYK 88, 24, 100, 10   CMYK 82, 33, 100, 24   CMYK 8, 36, 90, 0    CMYK 11, 85, 100, 2   CMYK 24, 100, 100, 23   CMYK 63, 97, 45, 55
```

## Page 056 - 3 Tickets                           Processing

**Visual description:** Color application montage across tickets, product, web, office/environmental, and digital signage.

```text
  3 Tickets                           Processing

May     Paramore
26      8:30 pm • TD Garden • Boston, MA
 Thu          UPS Basic Delivery




                                                    Official Fan Experience Partner




Sec                   Row                   Seat
309                    3                     14

 Get Directions                    Contact Us




  CHI 0 - 1              at          KS       1-0



Chicago Bears at Kansas City Chiefs
Mon Sep 18 • 7:30 PM
Arrowhead Stadium, Kansas City


 Sec                  Row                   Seat
 309                    3                  20-22
```

## Page 057 - Color usage

**Visual description:** Color usage balance chart showing primary colors dominating with smaller secondary/gradient accents.

```text
Color usage
This chart gives an approximation of how much each color should appear in the visual identity.




                                                     Primary Colors                              Secondary Colors
```

## Page 058 - How to use color

**Visual description:** Warm/cool and light/dark color theory diagram.

```text
How to use color
Our color theory works on two                Light
axes: light to dark and warm to
cool. Splitting our secondary
color palette into these
quadrants creates a system that
generates unlikely combinations
that can be functional, while still
retaining discernible contrast.
                                      Cool


The selection of color pairings is                   Warm
outlined over the next few
pages.




                                             Dark
```

## Page 059 - Functional color pairing

**Visual description:** Functional color pairing examples using square color blocks.

```text
Functional color pairing
Functional pairing organizes color in a clear way. These combinations can be used for a variety of communications, but work well to
call attention to content, product, and pattern applications.
```

## Page 060 - Vpography

**Visual description:** Functional color pairing swatch grid.

```text
Vpography
 + Broadcast
```

## Page 061 - Gradients

**Visual description:** Gradient applications: strokes and outlines, photo frames, cards, and badges.

```text
Gradients
Gradients are a subtle accent
                                     $10

                                     OFF
used to add emphasis, depth,
and hierarchy without
overpowering our layouts.



Gradients are primarily applied
as strokes or framing elements to   Strokes & outlines                     Photo Frames
highlight key content.



For specialty designs, gradients
may also be explored in limited,
expressive ways—such as text
strokes or divider lines—when                                       🔔 Turn on notifications
they support the overall concept.
                                     The Daily Deal                                    Explore
                                     Discover today’s hidden gem.
                                      Uncover Deal                                               ❤️ Add your faves



                                                 cards                             badges
```

## Page 062 - Gradient colors

**Visual description:** Gradient color examples showing monochromatic and two-color gradients from brand palette.

```text
Gradient colors
All gradients should be created using colors from the brand palette and follow functional pairing guidelines.




M o n o c h r o m at i c G r a d i e n t s                        T wo C o lo r G r a d i e n t s


Use monochromatic gradients built from a single                   Two-color gradients may be used when additional

brand color family                                                emphasis or energy is needed
```

## Page 063 - Gradient don’ts

**Visual description:** Gradient do-not examples: no fills, overlays, spotlights, large backgrounds, or competing gradients.

```text
Gradient don’ts
Gradients should never dominate the layout.




                                                                                                  🤘
                                 a b r aca da b r a !
                                                                   🫶       yo u h a d a
                 See Mother Monster live at Coachella

                                                                            Vivid                               T H E U LT I M AT E G I F T G U I D E


                                                                                            🙌
                                                                                                                Treat Dad like

                                                                                                                the G.O.A.T.

                                                                                                                this Father’s Day

                                                                                                                             Explore Events



                                                                                                      ☝️
                                                                               👏



        DON'T
                                            DON'T
                                           DON'T


        Use gradients as fills, overlays, or spotlights   Large gradient areas or backgrounds

            Gradients that compete with content rather than

                                                                                                           enhancing it
```

## Page 064 - OO

**Visual description:** Gradient/color applications montage across lowest price guarantee, app profile completion, email, tickets, and promos.

```text
                                                                                                                   OO

                                                                                                                   Your Best Deals
                                                                                                                    Are In The App


                                                                                                          Unlock   15% OFF In The App
                                                                                                             IN-APP PROMO CODE:    15WELCOME

                                                                                                                        Redeem 15% Off


WIN FREE

WIN FREE

 vividseats 12h
                                                             Vivid Seats
                         B ACKED B Y OUR                     To: Elyce Heffez

WIN FREE
          100% Buyer
                               Elyce, Check out your weekly ticket update

WIN FREE
          Guarantee
                                                             Today at 9:00 AM


WIN FREE

WIN FREE

DOECHII                                                       ticket
                  Delivered on time, every time.


  TICKETS

                                                             update
                                                                         PICKED JUST FOR YOU ELYCE



                         Second Level 204
                         Row 2 • 2-24 tickets
                         1 e ood                   $107 ea
Send Message                                                 Can’t Miss Games 🏆
```

## Page 065 - Logo color do’s and don’ts

**Visual description:** Logo color do/dont examples showing when to use one-color wordmark over colored backgrounds.

```text
Logo color do’s and don’ts
Since our brandmark includes four of our brand colors, there are shades and tones we should avoid placing the brandmark
on top of. If a certain color needs to be used and the logo hierarchy allows for it, use a one-color version of the logo or
wordmark instead.
```

## Page 066 - Symbol color do’s and don’ts

**Visual description:** Symbol color do/dont examples showing acceptable and unacceptable brandmark background pairings.

```text
Symbol color do’s and don’ts
Since our brandmark includes four of our brand colors, there are shades and tones we should avoid placing the brandmark
on top of. If a certain color needs to be used and the logo hierarchy allows for it, use a one-color version of the logo or
wordmark instead.
```

## Page 067 - Wordmark logo suite

**Visual description:** Wordmark logo suite across Indigo, Dark Navy, Teal, Blue, Cobalt, and image backgrounds.

```text
Wordmark logo suite
Our wordmark is flexible for different background colors. Our logo should ideally appear against a background of either our
primary brand colors or light or dark parts of images which allow enough contrast for clear logo visibility.
```

## Page 068 - Monochromatic lockups

**Visual description:** Monochromatic lockups across primary colors, white, and Dark Navy.

```text
Monochromatic lockups
Our logo should ideally appear against a background of either our primary brand colors or light or dark parts of images which
allow enough contrast for clear logo visibility.
```

## Page 069 - photography

**Visual description:** Section divider: stadium/fan photo with oversized photography type.

```text
photography
```

## Page 070 - Photography style

**Visual description:** Photography style page pairing descriptive text with performance image.

```text
Photography style
Vivid moments give us goosebumps. They’re
visceral, inspiring images that capture a split
second of pure transcendence—the kind of
moment that stays with you long after the lights
go down or the final whistle blows. These images
don’t just document live events, they preserve
the feeling of being there.




Through photography, we immortalize the
energy shared between artists, athletes, and
fans. The roar of the crowd, the intensity on
stage or on the field, the collective breath held
in anticipation. These moments recall the thrill of
live events and reignite the desire to experience
it again—to chase the next show, the next game,
and the next unforgettable night.


Images are for direction presentation purposes. Always ensure you have appropriate permission to use imagery in brand applications.
```

## Page 071 - user generated

**Visual description:** User-generated section divider with sports fan photo.

```text
user generated
```

## Page 072 - user generated fan-first experience,

**Visual description:** User-generated keyword page emphasizing fan-first, authentic, unfiltered, real moments, emotional contagion, socially native, and legit.

```text
user generated fan-first experience,

storytelling, authentic, unfiltered,
real moments, emotional contagion,

socially native, legit
```

## Page 073 - Fan Reactions   Atmosphere   Selfies                 Brand Moments

**Visual description:** User-generated examples: fan reactions, atmosphere, selfies, brand moments, vibes, fan fits, big plays and big notes, seat views.

```text
Fan Reactions   Atmosphere   Selfies                 Brand Moments




Vibes           Fan Fits     Big Plays & Big Notes   Seat Views
```

## Page 074 - editorial

**Visual description:** Editorial section divider with performance/stage photography.

```text
editorial
```

## Page 075 - editorial real moments, real emotion,

**Visual description:** Editorial keyword page emphasizing real moments, emotion, venues, performers, product, cultural relevance, authenticity, credibility.

```text
editorial real moments, real emotion,
real venues, real performers, product,
culturally relevant, authentic, credible
```

## Page 076 - Properly licensed   Un-edited   Immersive   Timely

**Visual description:** Editorial example labels: properly licensed, un-edited, immersive, timely.

```text
Properly licensed   Un-edited   Immersive   Timely
```

## Page 077 - royalty free

**Visual description:** Royalty-free section divider with football team/stadium image.

```text
royalty free
```

## Page 078 - royalty free licensed, scalable,

**Visual description:** Royalty-free keyword page emphasizing licensed, scalable, commercial-ready, flexible, neutral, controlled, optimized, cohesive.

```text
royalty free licensed, scalable,
commercial-ready, flexible, neutral,
controlled, optimized, cohesive
```

## Page 079 - Athletes        Atmosphere           Arrival to Encore

**Visual description:** Royalty-free examples: athletes, atmosphere, arrival to encore, in the moment, authentic lighting, fan POV.

```text
Athletes        Atmosphere           Arrival to Encore




In The Moment   Authentic Lighting   Fan POV
```

## Page 080 - Photography don’ts

**Visual description:** Photography do-not grid: unrelatable POV, artificial lighting, un-licensable figures, heavily retouched, not dynamic, forgettable moments, staged and posed, overly saturated.

```text
Photography don’ts


    Un-relatable POV   Artificial Lighting   Un-licensable Figures   Heavily Retouched




    Not Dynamic        Forgettable Moments   Staged & Posed          Overly Saturated
```

## Page 081 - Cards

**Visual description:** Cards page showing a structured visual container and card with Lady Gaga event details.

```text
Cards
Cards serve as structured visual
containers for presenting key content to
our fans. They effectively highlight                                  4px


important details, productions or value
props while maintaining a clear and
organized visual hierarchy, enhancing
readability and engagement.




                                               Lady Gaga
                                               Mon Sep 18 • 7:30 PM
                                               Allstate Arena


                                           💰
```

## Page 082 - Card sizes

**Visual description:** Card size page showing horizontal, vertical, and square cards, image ratios, 4px details, and 8px card corner radius.

```text
Card sizes
Cards can be horizontal, vertical,   1:1         4:3
or square. Image containers can
live as needed within these                             4px


spaces.


                                           4:3



Corner Radius is 8px.



If using imagery within the card,
ensure the imagery is sized
appropriately within the frame.

                                                 16:9




                                           💰
```

## Page 083 - Sample

**Visual description:** Sample cards across app, web, CRM module, and CTA block examples.

```text
Sample

cards                                                                                                        Newly Released

                                                                        Billie Eilish
Here are just a few of the many                                         Mon Sep 18 • 7:30 PM
                                                                                                        Chris Brown
                                                                                                        Mon Sep 18 • 7:30 PM

ways cards can be applied across                                        Venue Name
                                                                         From $100
                                                                                                        Soldier Field

                                                                                                        From $18
real-world use cases:


                                                                                        APP                      W EB
    Production imagery

    Lifestyle moments

    Modules in CRM and marketing

    CTA blocks for web or email                             JA N

                                                           07
                                                             Tue                                   Stay in the loop.


        Cubs vs. Marlins
                                                                                                   Update your preferences for

 M ay
        1:20 PM • Wrigley Field, Chicago, IL could go                                              better recommendations and

 26     up to 2 lines max before truncating in caset i
                                                                                                        instant event alerts.
  Thu   s long
Label   Event Tagging
          Event Tagging
                                                         Chicago Bears vs. Detroit Lions
                                                                                                      Download the App
              Z
            S A                                          7:30 PM • Ford Field
            Wed Feb 22 • 8:00 PM                         Find Tickets                          💰
            United Center, Chicago, IL
             From $100     Event Tagging

                                                                          C R M M OD U L E               CTA B LO C K
              L i sti n g s
```

## Page 084 - Card don’ts

**Visual description:** Card do-not examples: title overflow, circle thumbnails, date overlap, and improper text wrapping/truncation.

```text
Card don’ts
                  2026 Coachella Music Festival - 3 Day                   2026 Coachella Music Festival - 3 Day                        Performer or Event Title can wrap
                  Pass (1st Weekend: 4/10 - 4/12)                         Pass (1st Weekend: 4/10 - 4/12)...                           within 2 lines of text maximum & trun
                                                                                                                                                                           ca
                  (Sabrina Carpenter, Justin Bieber, ar
                                                     K                    Wed Feb 22 • 8:00 PM                                             f more...
                                                                                                                                       WediFeb
                                                                                                                                       tes     22 • 8:00 PM
                  Wed
                  ol ) Feb 22 • 8:00 PM                                                                                                United Center, Chicago, IL
                                                                          United Center, Chicago, IL
                  United Center, Chicago, IL                                                                                            From $100     Event Tagging
                                                                           From $100     Event Tagging
                    From $100    Event Tagging

                                                                                                                        DON'T

 DON'T
                                                   DON'T
                                                        Use circle thumbnails. They should always be square or rectangle,
 Allow Performer or Event title to run beyond 2 lines.    Bottom align image to content. It should be center aligned.   aligned with our image ratios.




    Billie Eilish
    Mon Sep 18 • 7:30 PM
    Venue Name
      From $100



   DON'T

   Put content over performer image card
```

## Page 085 - Trending Events Near You

**Visual description:** Product/app montage showing event cards, Spotify connection, and rewards/search UI.

```text
Trending Events Near You
   JAN
  07                                         L   in uk     p. V b      i e out                .
    Tue                                      e t e irst to no
                                             B   h   f         k   en our
                                                                   w wh     y


                                             avorite artists dro ti ets
                                             f                     p   ck   .


                                             Connect Spoti Now
                                                          fy




Chicago Bears @ Detroit Lions
7:30 PM • Ford Field
Find Tickets

 JAN                      FEB
                                                         9:41
 10                       01
  Tue                      Wed
                                                     $90 Rewards                       Chicago, IL


                                                         Find artist, team, or venue
                                                                                                            Map
On Sale Now              🔥Selling Fast
Bad Bunny                Bruno Mars                   ✨ Explore        ⚾ Sports            🎸 Concerts      🎭 Theater   Co   m   ed   y

7:30 PM                  7:30 PM
United Center            United Center
Find Tickets             Find Tickets                Continue Shopping                                  See All
 FEB                      FEB
 03                       07
  Tue                      Tue




🔥 Selling Fast           💰 Deals Available
Lil ayne                 arry Styles
```

## Page 086 - Find artist, team, or venue

**Visual description:** Collage search bar composition with artist, sports, and performer images.

```text
Find artist, team, or venue
```

## Page 087 - key art

**Visual description:** Section divider: stadium/fan photo with oversized key art type.

```text
key art
```

## Page 088 - Triangle

**Visual description:** Triangle geometry page showing equilateral triangle and 60-degree rule.

```text
Triangle
The Vivid Seats' triangle is
perfectly equilateral, meaning all
angles are the same 60°.



The arrow should primarily point
down but also can point up, left,
or right — meaning one flat side
should always be at a 90° or 0°
angle. This angle consistency
adds strength in the basic
geometry of our triangle in
relation to our brand mark.
```

## Page 089 - Triangle                            🔔 Turn on notifications

**Visual description:** Triangle usage examples: arrows, patterns, container/framing device, and emphasis.

```text
Triangle                            🔔 Turn on notifications




usage
                                                   ❤️ Add your faves

                                                              📍 Share your location




                                     UNLOCK YOUR $10 REWARD
Through placement and in
motion, it can used as a frame,          Complete Profile In The App
an arrow, and as a dynamic
shape to add branded depth to
                                              ARrows                                        Pat terns
an otherwise flat field of color.


                                           9:41

                                                                                      🔥 Hot Tickets




                                                                                                      Lolla 2025

                                     Container or
                                    framing device                                         Emphasis
```

## Page 090 - Triangle dont’s

**Visual description:** Triangle do-not examples for stretching, nonstandard triangle, and incorrect rotation.

```text
Triangle dont’s




  DON'T
                          DON'T
                         DON'T
                                             DON'T

  Stretch the triangle’s height   Stretch the triangle’s width   Use a triangle that is not our standard triangle   Rotate triangle so no flat edge at 0 or 90 degrees
```

## Page 091 - Last chance to win

**Visual description:** Key art applications montage across free tickets, Lowest Price Guarantee, app-only promo, partnerships, and LA Galaxy.

```text
Last chance to win


free tickets                                                                    LOW E S T


                                                                                PRICE

                                                                                G UA R A N T E E
                                                                                O N LY I N T H E A P P




                                      Hear your
                                                                                      O f f i c i a l F a n E x p e r i e n c e Pa r t n e r




                                       summer

                                      soundtrack                               WE’RE JOINING FORCES WITH THE


                                               live




                                       Find tickets on vividseats.com




                                      lowest ticket prices.

  Official Partner of the LA Galaxy
                                                more rewards.
                                                                                                                               Get Tickets
                                                            O N LY I N T H E                   app
```

## Page 092 - Iconography

**Visual description:** Iconography page with icon set and access button for icon library.

```text
Iconography
Small but mighty, icons are a visual
way of telling our fans about a piece
of information or function. Our suite
of functional icons is both ownable
and consistent with our brand
identity.



Icons are designed as intuitive
navigation within the brand’s visual
identity. They are required to
function in small spaces and are
simple and direct in design. Our Icon
library is hosted through
FontAwesome.


  Access Our Icon Library Here
```

## Page 093 - BACKED BY OUR

**Visual description:** Iconography application montage across app onboarding, buyer guarantee, in-app exclusive, ticket listing, and rewards benefit UI.

```text
                                                                                                                      BACKED BY OUR

 9:41
                                                                                                        100% Buyer

                       Sp otify
                                                                                                        Guarantee
                                                                                                     Delivered on time, every time.
            Spotify Connected!
 We’re ready to help you discover events and artists
  you’ll love, tailored just for you. Let’s get started!
                                                                                          Your Legend Benefits
Pick your favorites...                                                                         Collect 1 Stamp Per Ticket


                                                                                               10 Stamps = Reward Credit



                                                                                               Surprise Upgrades

                                                           In-App Exclusive
                                                                                               Birthday Discount Yearly
     Sza             Chris Brown          Passion Pit




 Tame Impala          Alicia Keys           William                                       9.5 Excellent
                                                                  Section 200
                                         Fitzsimmons
                                                                  Row 1 • 2 tickets           Fees Incl.
                                                                   Low Price in Section       $245 ea




    USHER              Rilo Kiley           Les Sins
```

## Page 094 - Animated Iconography

**Visual description:** Animated iconography guidance with mobile animation examples.

```text
Animated Iconography
Animated icons are used to:



   Bring energy and life to digital touch points

   Reinforce Vivid Seats’ rewards positioning

   Guide users’ attention and communicate actions
   clearly (favoriting, adding to cart, unlocking rewards)

   Add personality and consistency across all platforms



ANIMATION GUIDELINES



Ease-in/out: Use smooth easing to make animations feel
natural. Avoid abrupt starts or stops.



Scale & bounce: Use minimal scale or bounce to emphasize
interaction (ex: tapping a heart for “favorite”).
```

## Page 095 - Image-only or no extractable text

**Visual description:** Animated iconography application examples in Dark Navy/Indigo app contexts.

_No extractable text on this page._

## Page 096 - Emojis

**Visual description:** Emojis guidance page with emoji examples and do/dont principles.

```text
Emojis
Live events are emotional. Our brand reflects that energy. We use emojis to amplify excitement around live events,
communicate immediacy and excitement in fast-moving digital environments, and support emotional storytelling.
We do not rely on them for clarity, structure, or navigation.





EMOJIS SHOULD:

   Amplify emotion, not replace words

   Signal energy, excitement, and fandom

                                                                       🎟️ 👀 🎁 🏎️
                                                                       🎤 🎸 🏀 🔥
   Clarify meaning quickly (especially in mobile, push, and social)

   Feel curated—not cluttered




EMOJIS SHOULD NOT:

   Overwhelm copy

   Undermine trust or clarity



                                                                       🎭                                                 🤘                       🏈
   Be used within the checkout experience

   Feel juvenile or random

   Replace critical information (prices, dates, CTAs)


                     💰
                                                                                                  🎶
Guiding Principle:

If removing the emoji changes meaning, it shouldn’t be there.

        Favor simple, object-based emojis for universal recognition and consistency across devices
```

## Page 097 - Emojis don’ts

**Visual description:** Emoji do-not examples for selection and styling, including inconsistent device rendering and overuse/clutter.

```text
Emojis don’ts
S E L E CTION:                                                                                                                         STYLING:
Because emojis are controlled by platform operating                                                                                    Emojis are expressive accents, not structural elements.

systems, their appearance and legibility can vary across                                                                               They should support clarity and hierarchy without

devices, introducing inconsistency and accessibility risk.                                                                             disrupting readability.




            🪪                                            😬                                           👩🏾‍🦰                                       LET’S GO 🔥🔥🔥🔥🔥




                                                                                                                                         You unlocked rewards🏆✨🎉🤑
                                                                                                                                                                                        🎟️ My Tickets

                                                                                                                                                                                         ⚙️ Settings

                                                                                                                                                                                         👤 Profile
                                                                                                                                                                                                                              Bears 🐻 vs. Packers 🧀
                                                                                                                                                                                                                              Sunday 🗓️ 1PM 🕐

                                                                                                                                                                                                                              From 💵 $245




DON'T
                                        DON'T
                                     DON'T
                                        DON'T
                               DON'T
                                      DON'T

Visually complex emojis
                      Emojis that rely on subtle nuance
         Skin-tone modifiers
                          Over-style with emojis
              Replace structure with emoji
               Disrupt readability

   Intricate shading and fine line detail        Facial expression emojis are the most      Creates inconsistency across platforms
      Creates visual noise and reduces      Emojis are not a functional system          Clarity and trust come first.

   loses clarity at small sizes
                 inconsistent across platforms:
            Introduces unnecessary visual variation
     perceived brand polish.
              component.
                                 Don’t interrupt key information (price,
   Not instantly recognizable at a glance

         Apple = polished and expressive
        May unintentionally signal                   Avoid stacking & repetition           Avoid emojis as bullets or in place of      date, CTA) or place emojis before
                                                    Microsoft = stiff and awkward
          representation                                                                     icons or UI elements                        critical details

                                                 Meaning changes dramatically                                                                                                                                              Emojis should not appear in checkout
                                                 depending on facial rendering, and                                                                                                                                        or purchase flows
                                                 tone interpretation
```

## Page 098 - Your Lollapalooza Itinerary

**Visual description:** Emojis application examples across category filters, event cards, email/social, and itinerary alert.

```text
                                                                                                                                    Your Lollapalooza Itinerary

Sports Categories                                                                                                                  Event day schedule, your

                                                              Sat
                                                             Nov 19
                                                                        🔥 Selling Fast
                                                                       Cubs @ Rockies                               Find Tickets
                                                                                                                                   seat view, weather updates,
Select One or More                                           1:00PM    Coors Field • Denver, CO
                                                                                                                                   gate and entry instructions,
    All      🏈 AAF        🤼‍♂️ Amateur Wrestling              Sun
                                                             Nov 20
                                                                        🎁 Giveaway
                                                                       White Sox @ Cubs                             Find Tickets
                                                                                                                                   surprise rewards and more.
                                                             1:00PM    Wrigley Field • Chicago, IL

 🏈 Arena Football          ⚾ Baseball
                                                              M on      💰 Deals Available                                          the forecast is in:
                                                             Nov 21    Cubs @ Dodgers                               Find Tickets
 🏀 Basketball        🥊 Boxing & Fighting        College      1:00PM

                                                                                                                                     75°
                                                                       Dodgers Stadium • Los Angeles, CA


                                                                        👀 20 Fans Viewed
                                                                                                                                        r Str           ree   Mostly Sunny
                                                                                                                                                                      er   re
 ⚾ College Baseball          e-Sports                         Tue
                                                             Nov 23    Yankees @ Cubs
                                                                       u n l oc k e x c lu si v e a pp feat u res
                                                                                                                    Find Tickets
                                                                                                                                                p
                                                             7:00PM    United Center • Detroit, MI
 Extreme Sports          F1 Racing      🏈 Football                    ✔️ Event day schedule,

                                                                      📍your seat view, 🌤️ weather
                                                              MON       💰 Deals Availa
                                                                      updates,        ble and 🚪entry
                                                                                   gate
                                                             MAR 10   instructions,
                                                                       White Sox @ C   surprise
                                                                                         bs       perks🎁            Find Tickets
 🤸 Gymnastics            🏒 Hockey       🏇🏻 Horse Racing      2:00PM   and
                                                                       Wrigmore.
                                                                            ley Field • Chicago, IL
                                                                      the forecast is in:

 🥍Lacrosse          ⚾ Minor League Baseball                             75°           🌤️ Mostly Sunny
 ⚾ MLB           ⚽ MLS      Motorsports

 🏎️ NASCAR Racing           🏀 NBA

 🏀 NCAA Basketball           🏈 NCAA Football
                                                                      Your Bears seats just got upg

 🏀 NCAA Women’s Basketball              🏈 NFL                            Tap to get closer to the acti
 🏒 NHL           🏌️PGA     Racing       🤠 Rodeo           3 more notifications
                                                                                                                                             Liked by craig_love and 44,686 others
                                                                                                                                         vividseats Been playing on loop for hours 🪩
 🏉 Rugby          ⛸️ Skating     ⚽ Soccer                                                                                                🎶 #harrystyles #aperture #newmusic #webelongtogether

                                                                                                                                         September 19
  Sot     ball
                    VTieenn is
                         w 170 Evolle
                                 ents yball
```

## Page 099 - Emojis vs. Iconography

**Visual description:** Emojis vs. Iconography comparison for where emojis and icons are best used.

```text
Emojis vs. Iconography
Use Iconography when the goal is clarity, navigation, or product function. Emojis are part of the voice and tone system
and should enhance excitement or relatability. Do not use emojis in critical user flows (ex: checkout, my ticket
page, or payment screens) where clarity, trust, and focus are required.


 👉 EMOJIS ARE BEST FOR                                                    ICONS ARE BEST FOR

  Push notifications
                                                    Critical flows (checkout, my ticket page, payment screens)

   Social captions
                                                      App and website navigation (search, filter, profile, tickets)

   Marketing emails and subject lines (Can’t Miss Games 🏆, Just          Status indicators (success, error, loading, verified)

   Announced 📣)
                                                         Educational or important informational content (fan selling,
   In-app celebratory moments (purchase or rewards confirmed 🎉)
         policies, prices, rewards, dates)

   Communicating urgency or excitement
                                  Anywhere scalability and accessibility matter, or where
   Visualizing categories (🎸rock, 🏈 football, 🏎️ nascar)


              clarity or trust is required





 👉 WHY                                                                    WHY

Emojis add warmth, fun, and a conversational tone. Great for a
      Icons are controlled, consistent, and platform-agnostic. They
live-events brand built on excitement and rewards.
                   reinforce brand polish, legitimacy, and usability.
```

## Page 100 - tone and voice

**Visual description:** Section divider: fan/dance photo with oversized tone and voice type.

```text
tone and voice
```

## Page 101 - Tone and voice

**Visual description:** Tone and voice intro statement inside a blue panel.

```text
          Tone and voice

                Our voice is how we speak.

It’s who we are, and extends across all brand executions,
  including social media, paid ads, product, newsletters,
   press, and blog. Keep our voice consistent to establish
    cohesive brand recognition, while allowing for tonal
     flexibility to ensure that we can effectively reach

      fans across our entire ecosystem of messaging.
```

## Page 102 - Tone and voice

**Visual description:** Tone and voice page defining tone versus voice.

```text
Tone and voice
This is HOW we talk to our fans.



Our voice is how we speak. It’s who we are, and extends across all brand executions,

including product, social media, paid ads, customer service, emails, press, and blog.



We should always keep the Vivid Seats voice consistent to establish cohesive

brand recognition across our entire ecosystem of messaging.

TONE                                           VOICE


    Our personality; principles for
              Our attitude; how we adapt our

    how we always sound.                           voice situationally
```

## Page 103 - Our Voice

**Visual description:** Our Voice page listing Relatable, Reliable, Energetic, Entertaining, and Plugged in.

```text
Our Voice
Relatable      We speak like real fans because we are real fans. Grounded, conversational, and easy to connect
               with. Our voice reflects the moments, emotions, and decisions our customers actually experience.




Reliable
               We’re clear, legit, accurate, and trustworthy in everything we say. Our customers can
               count on us for confidence in their choices.




Energetic      We bring the excitement of live events into our voice. Dynamic, upbeat, and always in motion.
               Our tone reflects the anticipation and buzz that comes with getting tickets and showing up.




Entertaining
               We don’t just inform, we engage. Whether it’s a quick joke, a clever turn of phrase, or a
               cultural nod, we make our experience enjoyable to read and worth coming back to.




Plugged in     We stay close to what’s happening in music, sports, and culture, and it shows. Our voice is
               current, informed, and aware of trends, conversations, and what fans care about right now.
```

## Page 104 - Archetypes

**Visual description:** Archetypes page comparing Super Fan and Trusted Partner.

```text
Archetypes

Our voice stays consistent,   S U P E R FA N                                                     T R U S T E D PA R T N E R


but can be dialed up or

down depending on who

we’re talking to and where           We’re the fan who can talk about live events all day                 We know what you’re looking for, and our mission

                                     long — from our first show to the ones we can’t wait                 is to get you the best seats, at the best price, and
they are in the journey.


                                     to see. It’s where we’re most ourselves and most alive.
            total peace of mind so you can focus on the

                                                                                                          things that matter:

                                     We wear our heart on our sleeve and will scream and
We are a combination
               cry in public when our team wins the championship,                   getting hyped, getting your friends on board,

                                     or when the whole crowd gets on their feet for a                     and counting down the days.

of the two.
                                     standing ovation.

                                                                                                          We always have the time to give you the latest

                                     Being a fan is a defining part of our identity, and we               tour dates, find you the best seats (or even an

                                     want to get you to every event as possible and be                    upgrade), and get you free tickets for being a

                                     rewarded for it.                                                     loyal fan.
```

## Page 105 - Do’s and don’ts

**Visual description:** Do/dont cards for Keep It Simple, Talk Like A Human, and Be Inclusive.

```text
Do’s and don’ts
Keep it simple                                                     Talk like a human                                                   Be Inclusive

   Do:
                                                              Do:
                                                              Do:

   Use short, concise phrases to convey information                   We’re fans, talking directly to fans, and we’re                    We write for everyone and promote equal
   in the most effective hierarchy.
                                 honest, earnest, and authentic.
                                  opportunities. We’re respectful of diversity and
                                                                                                                                         difference.

   It can be overwhelming to look at a million tour                   There’s room for nuance because we always have
   dates, venue maps, and different pricing. And                      inspiration up our sleeve, share interesting                       Fans contain multitudes, and we speak to that wide,
   fans might be looking at different ticketing                       perspectives, and use energized language to get                    brilliant spectrum. A.R.M.Y. fans range in age from
   platforms at the same time to compare.
                           people pumped.
                                                   10 year olds to 80 year olds — we use language that
                                                                                                                                         acknowledges everyone.

   We make the choice easy by keeping it short,                       Example:
   sweet, and sharp. Use punchy headlines and                         We’re going. Are you?                                              Example:
   supporting copy that helps explain.
                              Grab your crew and lock in your spot tonight.                      Your night. Your way.
   Example: Seats You’ll Love




                                                                     Don’t:
                                                             Don’t:

  Don’t:

                                                                     Our personality is “that super fan” meets trusted partner           Avoid language that could cause harm or exclude others.
  Avoid linguistic backflips and hydra-headed CTAs.
                — never a promoter. Stay clear of jargon or slang that              Gut check for insensitivity, and remember that impact
  Don’t get in your own way.
                                        feels dated or overly complicated.
                                 outweighs intention.

  Example: Your gateway to an unparalleled live event experience     Example: Event Access Available Now.
                                                                                                                                         Example: Round up the guys and grab a beer.
                                                                     Complete your purchase to guarantee entry for you + your party.
```

## Page 106 - Style tips                             Referring to Vivid Seats

**Visual description:** Style tips page with house rules for writing, cases, hyphens, numbers, locations, inclusivity, and more.

```text
Style tips                             Referring to Vivid Seats

                                       We write out Vivid Seats — not VS or
                                       “Vivid.” If it’s our designed logo, you’ll see
                                       it presented as vividseats.

                                                                                         Cases and Hyphens

                                                                                         We don’t hyphenate these words or
                                                                                         capitalize them when they’re in the
                                                                                         middle of a sentence: email, website,
                                                                                                                                          Locations


                                                                                                                                          Spell out city names unless you’re really
                                                                                                                                          pressed for space. Example: San
                                                                                                                                          Francisco, not SF or San Fran. Write USA,
                                                                                         online, internet, Wi-Fi. Our CTAs are            not U.S.A.

                                                                                         always in title case. Example: “Get
                                       Language

These are some of our house                                                              Tickets”.

                                                                                                                                          Spell it Out

                                       We write in American English. Example:
rules, specific to Vivid Seats, that   “Favorite team colors,” not “favourite            Contractions

                                                                                                                                          Avoid using abbreviations and acronyms
                                                                                                                                          if there’s a chance some fans might not
                                       team colours.”

                                                                                         We like them. Use contractions when you          know it. Spell it out first, then move the
help keep our writing consistent.                                                        can — they’re conversational and                 shortened version.

                                       Keep it Positive
                                 friendly.

We generally defer to the AP           Write in positives, not negatives. Our                                                             Dates and Years

                                       voice is celebratory, so we say “The best         Commas

Style Guide, but there are a few       moments are experienced live,” not “If                                                             Spell out days and capitalize days of the
                                       you don’t get tickets, you’ll miss the            We employ the serial/Oxford comma.               week unless you’re really pressed for
                                                                                         Example: “Yes to experiencing it live,
exceptions. When in doubt,
           experience of a lifetime.” We inspire
                                                                                         reserved parking, and free tickets.”

                                                                                                                                          space. Use figures for dates and years.
                                                                                                                                          Example: Monday, July 11, not Mon July
                                       people, rather than driving FOMO.

don’t hesitate to reach out.                                                                                                              11th.


                                       Use an Active Voice
                             En-Dashes and Em-Dashes

                                                                                                                                          Inclusivity

                                       Keep it in the active voice and avoid the         Use an en-dash when showing range.
                                       passive voice. Example: “Hi Ricky, you’re         Example: November 12–13.
                      Use everyone’s proper pronouns and use
                                       logged into your account.” Not: “This                                                              they/them if you’re unsure.

                                       account has been logged into by Ricky.”
         Numbers
                                        Avoid violent, mental health, ableist,
                                                                                                                                          ageist, or racist terms like “killer concert,”
                                                                                         Spell out a number if it starts a sentence,
                                       Hashtags
                                                                                          “crazy good game,” “crippled by
                                                                                         or if it’s conventionally spelled out.
                                                                                                                                          anticipation,” and “grandfathered-in.”

                                       When referencing single-word names or             Example: “Fifty tickets left, but we’re
                                       words, etc., add the # in front, capitalize       giving 2 of them away.” Write decades            Avoid using the gender binary when
                                       the first letter, and capitalize it to context.   like this: 90s. Not like this: 90’s, nineties,   addressing fans. “Ladies and gents,” or
                                       Example: #VividSeats, #RewardsProgram.
          or the 1990’s. Write one through nine and        “boys and girls” implies we’re only
                                                                                         first through ninth as words. Use numerals       speaking to a binary audience. We
                                                                                         for percentages. Example: 5%.                    always want to speak to everyone.
```

## Page 107 - In-App Exclusive

**Visual description:** Tone/voice applications montage across app promo, push, checkout, and support examples.

```text
 In-App Exclusive
                                                                      9:41                                                                    ✨Manifesting Coachella?


Lower prices,
                                                                                                                                                                                                                    Get Coachella Tickets

                                                                                                                                              Secure the fit. Secure the tickets.

guaranteed.                                                                                                                                          vividseats
We’re giving you the best deal in the game.
Only in the Vivid Seats app.

                                                                                                                                      vividseats

Try to find a cheaper ticket (good luck!).                                          You
                                                                                    You   got
                                                                                           ot the lowest
                                                                                              the lo     price.
                                                                                                     est price
                                                                                                                                              You’ve unlocked $45 off 🔓

                 Shop in the App
                                                                  S  ctionst3and
                                                                  Gerand      19 • 429
                                                                                   Row•32
                                                                                       Row 32                                                 Cash in your rewards now.
                                                                                                                                                                                                         P u s h N o t i f i c at i o n s
                                                                  $26
                                                                  $66    ea
                                                                         ea                                            10.0 Fantastic
                                                                                                                       10.0 Fantastic




                                                                         Buy
                                                                         Buy   Now
                                                                                ow, Pay
                                                                                    Pay Later Learn M
                                                                                        Later Learn More
                                                                                                      ore




                                                                           Lowest Price Guarantee
                                                                  Eve n t DETAILS
                                                                               Found a cheaper ticket after                                                                             🏀 Bulls schedule just dropped
                                                                            buying? We’ll pay you 115% of the
                                                                          Miami Marlins at Chicago Cubs
                                                                            difference. * Terms apply.                                                                                  82 chances to be there. Bulls
                                                                          Fri, Aug 5, 2025 • 1:20 PM



                                                                                                                         Order No. 19384031
                                                                                                                                                                                        schedule is live. Lock in your              Find Tickets
            9:41

                                                                           nited Center, Chicago, IL
                                                                                                                                                                                        tickets + rewards now.
                                                                  Eve n tUDETAILS
                                                                         1901 W Madison St, Chicago, IL 60612
                                                                                                                                                                                        June 9




                                                                                                                                                               b                  by

                                                                          Miami Marlins at Chicago Cubs

                                                                                                                                         Tickets will e delivered
                                                                  De l i ve ry
                                                                          Fri, Aug 5, 2025 • 1:20 PM
                                                                          2 Tickets                           Checkout
                                                                                                              Checkout




                                                                                                                                         W ,O 8                        :
                                                                                                 vegas.com
                                                                          Thu, Aug 4
                                                                          United Center, Chicago, IL

                                                                          1T9his
                                                                              01 is
                                                                                 W Madison St, Chicago, IL 60612
                                                                                    your estimated delivery date.
                                                                                                                                           ed    ct th at 11 59PM                       You left tickets on deck


                              9:41                                        Mry
                                                                  De l i ve obile Ticket Transfer

                                                                          When your tickets are ready, we’ll send a ticket transfer

                                                                          offer to your email.
                                                                                                                                         Your purchase is protected by our

                                                                                                                                         100% Buyer Guarantee,             which
                                                                                                                                                                                        Don’t strike out now. Your Cubs
                                                                                                                                                                                        vs. Tigers tickets are still                Find Tickets

                                                                          Thu   , Aug 4                                                                                                 available 👀.

                            Tuesday, 23 June                                                                                             ensures you will get your tickets prior
                                                                          This is your estimated delivery date.
                                                                                                                                                                                               7
                                                                                                                                                         .

                                                                          Shop with Peace of Mind                                                                                       June

                                                                          We guarantee valid tickets delivered in time for the event
                                                                                                                                         to your event
                                                                          Mobile Ticket Transfer
                                                                          or your money back.


                                                                          When your tickets are ready   , we’ll send a ticket transfer
                   Eleanor Pena                                          no



                                                                                                                                         Common Questions
                                                                          offer to your email.
                    John Baily                                    ✨ P   RE M I UM P ER K S
                   Bears
                     Johngame  this Sunday. Prices are cheap!

                           Baily
                    Can you bring a big salad? I’m on dessert
                   You in?you bring a big salad? I’m on dessert
                     Can                                                 Shop with Peace of Mind
                    duty.
                      duty.
                                                                         Unlimited Food & Beverage
                                                                         E
                                                                          We guarantee valid tickets delivered in time for the event

                                                                          njoy all-inclusive food & beverage options.
                                                                                                                                                                                        🐝 Queen Bey is calling

                                                                                                                                                          H ?
                                                                         or your money back.


                                                                                                                                                                                        Don’t let these Beyoncé tickets
                                                                                                                                                                                                                                    Find Tickets
                                                                        REPM I UM g
                                                                            arkin    Included
                                                                                   P ER KS                                                      Need           elp                      slay someone else first.
                   Bear down 🐻👇                                   ✨ P
                                                                   ao
                                                                          Take the drama out of driving with a reserved spot or
                   Weather: freezing. Crowd: electric.
                 parking pass.                                                                                                  June 6

                                                                          Unlimited Food & Beverage
                   Get Chicago Bears tickets now.
                                                                          Enjoy all-inclusive food & beverage options.
                                                                         Food     & Beverage Voucher Included
                                                                         Redeem for select food & beverages at the venue.
                                                                          Parking Included
                                                                          Take the drama out of driving with a reserved spot or
                                                                         Access to Club/Lounge
                                                                          parking pass.
```

## Page 108 - Image-only or no extractable text

**Visual description:** End card with app icon over concert crowd/confetti photo.

_No extractable text on this page._

## Page 109 - Any questions?

**Visual description:** Final contact slide with brandstandards@vividseats.com on Dark Navy.

```text
Any questions?
brandstandards@vividseats.com
```

