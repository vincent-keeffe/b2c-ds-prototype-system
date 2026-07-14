# Color Tokens (SHARED)

**Platform:** SHARED · **Namespace:** `--vs-color-*` (Tier 2 — semantic roles) + `--vs-{family}-{step}` (Tier 1 — raw ramps) · Closed sub-namespace: `--vs-map-*` (seating-map zones — lives in `map-colors.md`, **MAP USE ONLY**, never in product UI)
**Status:** SOLIDIFIED — v1.3 (May 2026; dated amendments through July 1 2026 noted inline) · Phase-2 restructure July 6 2026 (layout only — zero value changes)
**WCAG standard:** AA minimum (4.5:1 text, 3:1 large text / UI components)

> This file governs every color in the system, in two tiers: the **Tier 1 raw ramps** (the palette — §1.3 is the canonical inventory) and the **Tier 2 semantic role layer** that sits on top of them (what components bind). Components reference the **highest-level token that exists** — a semantic `--vs-color-*` role. A raw hex or a bare ramp step in component CSS is a defect unless a spec documents it with a `/* component-locked */` comment.
>
> **Theming model (Approach A):** Semantic tokens have **one name, two values**. Light values live on `:root`; dark values live on `[data-theme="dark"]`. Components always reference the semantic token (`var(--vs-color-surface)`) and never write theme-specific code. Flipping the `data-theme` attribute on `<body>` re-resolves every semantic token everywhere at once. **Subtree dark islands** — placing `data-theme="dark"` on a page REGION (e.g. a hero on dark imagery) so everything inside re-resolves dark — **are sanctioned in product UI; contact-sheet demos still render once and flip only with the global toggle** (Vince, July 7 2026).
>
> Load order: the Tier 1 ramps must be defined before the semantic layer resolves — both live in this file, in that order. Contact sheets keep an inline synced copy of both (see §2.1).

---

## 1. Token tables

### 1.1 Mental model — two tiers

VS color tokens work in two tiers:

**Tier 1 — Ramp tokens** (§1.3 below): Raw scales like `--vs-cobalt-450`, `--vs-gray-100`. These are the palette — don't use them in components directly.

**Tier 2 — Semantic role tokens** (§1.4–§1.5): Intent-named tokens like `--vs-color-primary`, `--vs-color-on-primary`. These are what components reference. Changing a theme means re-mapping tier-2 tokens to different tier-1 values — component code stays unchanged.

### 1.2 Token anatomy

```
--vs-color-{role}-{variant}
         │         │
         │         └─ on / container / on-container / dim / inverse / etc.
         └─ primary · secondary · accent · surface · background · outline ·
            error · success · warning · info · scrim · inverse
```

### 1.3 Tier 1 — complete ramp reference (theme-independent)

The full Tier 1 ramp palette. Every step listed here is the canonical raw value — components and semantic role tokens reference these. **This block is the canonical ramp inventory for the whole system**; a step that is not listed here does not exist (see §3 Anti-drift). Steps marked **(NEW …)** were added after the original palette import — dates in the comments; see Version history at the end of this file.

> **About the `-200` step.** Every brand and functional ramp ships a `-200` tint — the lightest visibly-colored tonal step, sitting between `-100` (container fill) and `-300` (mid-light). Common uses: light text on a deep tonal container (e.g., `magenta-200` on `magenta-600`); light hover state on dark surfaces; secondary-emphasis tinted icons. All `-200` steps are canonical ramp members.

```css
/* ============================================================
   NEUTRAL — Gray + ink/light alphas
   ============================================================ */

/* Gray */
--vs-gray-50:  #F6F6FB;
--vs-gray-100: #EFEFF6;
--vs-gray-200: #D3D3DC;
--vs-gray-300: #A0A2B3;
--vs-gray-400: #717488;
--vs-gray-500: #474B5E;
--vs-gray-600: #101435;   /* (re-slotted July 1 2026) raised dark neutral — app page-canvas dark / dark surface (= --vs-dark-1) */
--vs-gray-700: #04092C;   /* (NEW July 1 2026) darkest neutral ink / dark canvas endpoint (= --vs-dark) */

/* White + alpha (10–90 in 10% steps) */
--vs-white:    #FFFFFF;
--vs-white-10: #FFFFFF19;
--vs-white-20: #FFFFFF33;
--vs-white-30: #FFFFFF4C;
--vs-white-40: #FFFFFF66;
--vs-white-50: #FFFFFF7F;
--vs-white-60: #FFFFFF99;
--vs-white-70: #FFFFFFB2;
--vs-white-75: #FFFFFFBF;   /* off-grid 75% step — Seat Listing "Viewed" pill bg (light) */
--vs-white-80: #FFFFFFCC;
--vs-white-90: #FFFFFFE5;

/* Dark (ink) + alpha (0–90 in 10% steps) */
--vs-dark:     #04092C;
--vs-dark-0:   #04092C00;  /* 0% — fully transparent navy; gradient top stop (image-protect-top) */
--vs-dark-10:  #04092C19;
--vs-dark-20:  #04092C33;
--vs-dark-30:  #04092C4C;
--vs-dark-40:  #04092C66;
--vs-dark-50:  #04092C7F;
--vs-dark-60:  #04092C99;
--vs-dark-70:  #04092CB2;
--vs-dark-75:  #04092CBF;   /* off-grid 75% step — Seat Listing "Viewed" pill bg (dark) */
--vs-dark-80:  #04092CCC;
--vs-dark-90:  #04092CE5;

/* Dark surfaces — additional tiers between #04092C and indigo-600 */
--vs-dark-1:   #101435;   /* (NEW v1.3) Slightly raised dark surface */
--vs-dark-2:   #242947;   /* (NEW v1.3) Inset / elevated dark surface */

/* Highlight gradient — selected-state accent (e.g. Seat Listing --highlight 2px
   border). ACCENT USE ONLY — never a fill on a solid background. Theme-independent.
   Endpoints are foundation values; the composed gradient references them so usage
   stays tokenized to base. Also the EXAMPLE paint (one among others, never the
   hardcoded binding) for the shared marketing-frame recipe — shared/marketing-frame.md
   (Vince, July 8 2026). */
--vs-highlight-from: #374EF3;   /* vivid blue */
--vs-highlight-to:   #F33FC0;   /* vivid pink-magenta */
--vs-gradient-highlight: linear-gradient(90deg, var(--vs-highlight-from), var(--vs-highlight-to));


/* ============================================================
   BRAND — Magenta · Teal · Cobalt · Indigo
   ============================================================ */

/* Magenta — brand secondary (was primary pre-rebrand) */
--vs-magenta-100: #FBE5F3;
--vs-magenta-200: #F7B4DF;   /* Light tint — dark-mode on-secondary-container text */
--vs-magenta-300: #E07BBD;
--vs-magenta-400: #CE3197;
--vs-magenta-500: #8F1564;
--vs-magenta-600: #440C36;

/* Teal — brand accent / highlight */
--vs-teal-100: #DAFAFB;
--vs-teal-200: #B5F5F8;
--vs-teal-300: #78E4E8;
--vs-teal-400: #13BDC3;
--vs-teal-500: #1C94A5;
--vs-teal-600: #086E88;

/* Cobalt — brand primary (post-rebrand) + info */
--vs-cobalt-100: #D6E6FD;
--vs-cobalt-200: #AFCEFB;
--vs-cobalt-300: #75AAF6;
--vs-cobalt-400: #277CF4;
--vs-cobalt-450: #1C6CDC;    /* (NEW v1.1) Primary interactive — 4.97:1 on white ✓ AA */
--vs-cobalt-500: #0951B6;
--vs-cobalt-600: #003B90;

/* Indigo — trust / Buyer Guarantee + dark-mode trust */
--vs-indigo-100: #F2F0FF;
--vs-indigo-200: #D9D6FD;
--vs-indigo-300: #A69FE2;
--vs-indigo-325: #9B83F7;    /* (NEW June 1 2026) App RNP secondary-dark accent; dark-mode Indigo tag outline/text label */
--vs-indigo-350: #8477D9;    /* Supporting tint — dark-mode trust */
--vs-indigo-400: #5D50CB;
--vs-indigo-450: #4038A6;    /* (NEW v1.3) Dark-mode supporting tone */
--vs-indigo-500: #312784;
--vs-indigo-600: #211A58;


/* ============================================================
   FUNCTIONAL — Green · Red · Yellow · Orange
   ============================================================ */

/* Green — success */
--vs-green-100: #E6FFED;
--vs-green-200: #BEF2CD;   /* Light tint — dark-mode success-container @ 25% alpha */
--vs-green-300: #85E8A1;
--vs-green-400: #4AC76D;
--vs-green-500: #19AA61;
--vs-green-600: #008442;

/* Red — error */
--vs-red-100: #FEECEC;
--vs-red-200: #FFB1BA;
--vs-red-300: #FF7079;     /* On dark surface: error icon / outline color */
--vs-red-400: #F93C3A;     /* On dark surface: error fill */
--vs-red-500: #DC1818;
--vs-red-600: #9D0706;

/* Yellow — warning (dark theme) + rewards/highlight palette */
--vs-yellow-100: #FFF9D6;
--vs-yellow-200: #FFF099;
--vs-yellow-300: #FFE75C;    /* Light yellow — on-warning-container text in dark theme */
--vs-yellow-400: #FCD72D;    /* Mid yellow — warning fill in dark theme */
--vs-yellow-500: #FFC000;
--vs-yellow-600: #E8A93A;
--vs-yellow-700: #3D2C00;    /* (NEW v1.3) Deep ocher — warning-container bg in dark */

/* Orange — warning (light theme) + promo/urgency */
--vs-orange-100: #FFF5F0;
--vs-orange-200: #FFD5C0;
--vs-orange-300: #FEA071;
--vs-orange-400: #FE894E;
--vs-orange-500: #F76E27;
--vs-orange-600: #D54700;


/* ============================================================
   SUPPORTING — Blue · Lime (no semantic-role binding)
   ============================================================ */

/* Blue — supporting only; Info uses Cobalt ramp, NOT Blue */
--vs-blue-100: #D9F2FC;
--vs-blue-200: #B3E4F9;
--vs-blue-300: #7AD0F5;
--vs-blue-400: #27B2EF;
--vs-blue-500: #0983B6;
--vs-blue-600: #065474;

/* Lime — supporting only; available for data viz + extended accents */
--vs-lime-100: #F3F7DE;
--vs-lime-200: #E8EF9F;
--vs-lime-300: #C4D75D;
--vs-lime-400: #94BE24;
--vs-lime-500: #62A10A;
--vs-lime-600: #2D6D1B;
```

### 1.4 Tier 2 — semantic roles (Light / Dark / Role)

Theme-resolved via `[data-theme]` (Approach A) — one name, two values, merged below into a single table per role group. Tokens whose Dark cell says ***no dark override*** are not redefined in `[data-theme="dark"]` and resolve to their light value in both themes. Components that bind a bare Tier-1 ramp value directly (only where a spec documents it) do NOT theme-flip — they need their own explicit `[data-theme="dark"]` override where a dark variant is intended.

The copy-paste reference CSS for everything below is in §1.5 — the CSS comments there are normative too.

#### 1.4.1 Primary — Cobalt (interactive controls)

Used for: primary CTAs, active states, focus rings, links, selected states, interactive UI controls. Replaces `magenta-400` (`#CE3197`) as of the April 2026 rebrand.

| Token | Light | Dark | Role / use |
|---|---|---|---|
| `--vs-color-primary` | `cobalt-450` `#1C6CDC` | `cobalt-400` `#277CF4` | Primary CTAs, controls, focus, links. Dark = brighter Cobalt — 4.1:1 on dark canvas, brand-coherent |
| `--vs-color-on-primary` | `white` `#FFFFFF` | `white` `#FFFFFF` | Text/icon on primary — 4.97:1 on light primary ✓ AA |
| `--vs-color-primary-container` | `cobalt-100` `#D6E6FD` | `cobalt-600` `#003B90` | Tonal chip/tag/button bg; dark = deep tonal |
| `--vs-color-on-primary-container` | `cobalt-600` `#003B90` | `cobalt-200` `#AFCEFB` | Text on primary container — 8.18:1 ✓ AAA (light) |
| `--vs-color-primary-container-pressed` | `cobalt-200` `#AFCEFB` | `cobalt-500` `#0951B6` | Pressed fill for container-model interaction — web Secondary button pressed (Vince, July 9 2026). Light: `on-primary-container` ink 6.43:1 ✓ AA; primary stroke 3.09:1 ≥3:1 non-text ✓. Dark: the interaction stop adjacent to the cobalt-600 dark container (same cobalt-500 stop `primary-dark` binds); `on-primary-container` ink 4.55:1 ✓ AA |
| `--vs-color-primary-tint` | `rgba(39, 124, 244, 0.25)` (cobalt-400 @ 25%) | ***no dark override*** | Interactive cobalt tint on DARK CHROME (`.vs-surface-dark` light-theme dark islands) — e.g. web Secondary (white-stroke) hover (Vince, July 9 2026). Theme-independent; follows the established brand-hue @ 25% dark-tint pattern (§2.3) |
| `--vs-color-primary-dim` | `cobalt-300` `#75AAF6` | `cobalt-300` `#75AAF6` | Soft cobalt tint |
| `--vs-color-primary-dark` | `cobalt-500` `#0951B6` | `cobalt-500` `#0951B6` | Darker-cobalt hover stop for the **PRIMARY (filled) button's own primary-filled bg** — NOT a general button-hover token (re-scoped July 9 2026; Secondary hover = `primary-container`, see Superseded values). 7.33:1 on white; dark: hover/pressed (darker than fill) |
| `--vs-color-primary-darker` | `cobalt-600` `#003B90` | `cobalt-600` `#003B90` | Pressed on primary bg |

#### 1.4.2 Secondary — Magenta (brand expression)

Used for: marketing surfaces, brand moments, promotional highlights, logo context, brand-forward editorial elements. **Magenta is NOT used for interactive controls or CTAs** — it is a brand expression color, not an action color.

| Token | Light | Dark | Role / use |
|---|---|---|---|
| `--vs-color-secondary` | `magenta-400` `#CE3197` | `magenta-400` `#CE3197` | Brand expression, marketing |
| `--vs-color-on-secondary` | `white` `#FFFFFF` | `white` `#FFFFFF` | Text on secondary — 4.66:1 ✓ AA (marginal; not for small/light text) |
| `--vs-color-secondary-container` | `magenta-100` `#FBE5F3` | `magenta-600` `#440C36` | Light magenta surface; dark = deep magenta tonal |
| `--vs-color-on-secondary-container` | `magenta-500` `#8F1564` | `magenta-200` `#F7B4DF` | Text on secondary container — 7.16:1 ✓ AAA light (Vince, June 5 2026); dark per D6 |
| `--vs-color-secondary-dim` | `magenta-300` `#E07BBD` | `magenta-300` `#E07BBD` | Soft magenta tint |
| `--vs-color-secondary-dark` | `magenta-500` `#8F1564` | `magenta-500` `#8F1564` | Deeper magenta |
| `--vs-color-secondary-darker` | `magenta-600` `#440C36` | `magenta-600` `#440C36` | Deepest magenta |

#### 1.4.3 Accent — Teal (complementary brand accent)

Used for: secondary chips, supporting accents, complementary decorative elements, data visualization accent.

| Token | Light | Dark | Role / use |
|---|---|---|---|
| `--vs-color-accent` | `teal-400` `#13BDC3` | `teal-400` `#13BDC3` | Complementary brand accent — pops on dark |
| `--vs-color-on-accent` | `dark` `#04092C` | `dark` `#04092C` | Text on accent — DARK ink, 8.5:1 ✓ AAA (teal is too light for white text) |
| `--vs-color-accent-container` | `teal-100` `#DAFAFB` | `teal-600` `#086E88` | Teal tonal surface; dark = deep teal tonal |
| `--vs-color-on-accent-container` | `teal-600` `#086E88` | `teal-300` `#78E4E8` | Text on accent container — 5.1:1 ✓ AA (light) |
| `--vs-color-accent-dim` | `teal-300` `#78E4E8` | `teal-300` `#78E4E8` | Soft teal tint |
| `--vs-color-accent-dark` | `teal-500` `#1C94A5` | `teal-500` `#1C94A5` | Readable teal-adjacent text |

> ⚠ `--vs-color-accent` (`#13BDC3`) must **NEVER** be used as text on white. Teal on white is only ~2.0:1 — not readable. Use `--vs-color-accent-dark` or `--vs-color-accent-container` for readable teal-adjacent contexts.

#### 1.4.4 Brand Trust — Indigo (Buyer Guarantee / trust surfaces)

Used for: guarantee seal, trust badges, rewards tier levels, editorial trust elements. Unchanged by the rebrand.

| Token | Light | Dark | Role / use |
|---|---|---|---|
| `--vs-color-trust` | `indigo-400` `#5D50CB` | `indigo-350` `#8477D9` | Buyer Guarantee, trust surfaces; dark = existing supporting tint, legible on dark (D4) |
| `--vs-color-on-trust` | `white` `#FFFFFF` | `white` `#FFFFFF` | Text on trust — 4.7:1 ✓ AA; indigo-350 is dark enough for white text |
| `--vs-color-trust-container` | `indigo-100` `#F2F0FF` | `indigo-500` `#312784` | Trust tonal surface; dark = deep tonal |
| `--vs-color-on-trust-container` | `indigo-600` `#211A58` | `indigo-300` `#A69FE2` | Text on trust container — 9.0:1 ✓ AAA (light) |
| `--vs-color-trust-dark` | `indigo-500` `#312784` | `indigo-450` `#4038A6` | Deeper trust tone |

#### 1.4.5 Highlight — semantic alias for Teal/Accent (v1.3 — May 2026)

Same hex stack as Accent. Different semantic name for usage contexts where "highlight" is the right read (rewards promotion, content emphasis, callouts). Material-style naming for the third brand-color slot — kept distinct from Accent so intent is legible in component code. Vince confirmed Highlight uses Teal, May 14 2026.

| Token | Light | Dark | Role / use |
|---|---|---|---|
| `--vs-color-highlight` | `teal-400` `#13BDC3` | `teal-400` `#13BDC3` | Highlight accent (same as accent) |
| `--vs-color-on-highlight` | `dark` `#04092C` | `dark-1` `#101435` | Dark ink (teal too light for white); dark theme = slightly raised dark |
| `--vs-color-highlight-container` | `teal-600` `#086E88` | `teal-600` `#086E88` | Deep teal tonal |
| `--vs-color-on-highlight-container` | `teal-300` `#78E4E8` | `teal-300` `#78E4E8` | Light teal text on deep tonal |
| `--vs-color-highlight-dark` | `teal-500` `#1C94A5` | ***no dark override*** (resolves `#1C94A5`) | Deeper highlight tone |

#### 1.4.6 Surface & background

The VS surface system uses a 4-level light hierarchy. Surfaces are always lighter than the content on them. The `surface-dark` family is the **always-dark** set (nav, footer, hero, marketing) — it stays dark in both themes.

| Token | Light | Dark | Role / use |
|---|---|---|---|
| `--vs-color-background` | `gray-100` `#EFEFF6` | `gray-600` `#101435` | Neutral page canvas (app screens: Ticket Tab list bg). Cards (`surface-bright`) lift off it. Distinct from `surface-variant` (Checkout canvas, dark `#04092C`). (July 1 2026) |
| `--vs-color-surface` | `white` `#FFFFFF` | `dark-1` `#101435` | Default card / panel bg |
| `--vs-color-surface-dim` | `gray-50` `#F6F6FB` | `dark` `#04092C` | Muted surface, recessed panels; dark = same as canvas |
| `--vs-color-surface-container` | `gray-100` `#EFEFF6` | `dark-2` `#242947` | Input bg, inset surfaces, pill chips |
| `--vs-color-surface-container-low` | bespoke `#F8F8FB` | `var(--vs-dark-2)` `#242947` — promoted from the app contact sheet (Vince, July 7 2026) | Hover tint between white and surface-container — bespoke step (not a gray ramp value) |
| `--vs-color-surface-variant` | `gray-100` `#EFEFF6` | `dark` `#04092C` | Neutral-variant canvas: page bg behind elevated cards (Checkout 2.0), alternate card bg, table row tint. Dark re-themed from indigo-600 `#211A58` (unused) June 25 2026 — recessed band beneath surface-bright cards |
| `--vs-color-surface-bright` | `white` `#FFFFFF` | `dark-2` `#242947` | Elevated modal / dialog surface |
| `--vs-color-surface-dark` | `dark` `#04092C` | `dark` `#04092C` | Dark canvas (nav, footer, hero) — unchanged in dark theme |
| `--vs-color-surface-dark-dim` | `indigo-600` `#211A58` | `indigo-600` `#211A58` | Slightly lifted dark surface — unchanged |
| `--vs-color-surface-dark-raised` | `indigo-500` `#312784` | `indigo-500` `#312784` | Elevated dark card — unchanged |

#### 1.4.7 On-surface ink (text & icons)

| Token | Light | Dark | Role / use |
|---|---|---|---|
| `--vs-color-on-surface` | `gray-700` `#04092C` | `white` `#FFFFFF` | Default (primary) text/icon on light surfaces — type binds this. (Repointed gray-600→gray-700 July 1 2026 when `#04092C` re-slotted to gray-700; color unchanged) |
| `--vs-color-on-surface-2` | `gray-500` `#474B5E` | `white-70` `#FFFFFFB2` | Secondary text |
| `--vs-color-on-surface-3` | `gray-400` `#717488` | `white-50` `#FFFFFF7F` | Tertiary / helper text |
| `--vs-color-on-surface-4` | `gray-300` `#A0A2B3` | `white-30` `#FFFFFF4C` | Placeholder text |
| `--vs-color-on-surface-variant` | `gray-500` `#474B5E` | `white-70` `#FFFFFFB2` | Text on surface-variant bg |
| `--vs-color-on-surface-dark` | `white` `#FFFFFF` | `white` `#FFFFFF` | Primary text on dark surfaces (always-dark set — still on dark) |
| `--vs-color-on-surface-dark-2` | `white-70` `#FFFFFFB2` | `white-70` `#FFFFFFB2` | Secondary on dark |
| `--vs-color-on-surface-dark-3` | `white-50` `#FFFFFF7F` | `white-50` `#FFFFFF7F` | Tertiary on dark |

#### 1.4.8 Outline — borders and dividers

| Token | Light | Dark | Role / use |
|---|---|---|---|
| `--vs-color-outline` | `gray-200` `#D3D3DC` | `white-30` `#FFFFFF4C` | Standard border; dark = the system's alpha-on-white dark-border treatment |
| `--vs-color-outline-variant` | `gray-100` `#EFEFF6` | `white-10` `#FFFFFF19` | Subtle divider, muted border |
| `--vs-color-outline-focus` | `cobalt-450` `#1C6CDC` | `cobalt-300` `#75AAF6` | Focus ring (cobalt primary) |
| `--vs-color-outline-error` | `red-500` `#DC1818` | `red-400` `#F93C3A` | Error border on inputs; dark = brighter red |

#### 1.4.9 Functional — Error · Success · Warning · Info (+ Status)

Each functional role has: base · on-base · container · on-container. Light containers are the `-100` saturated light tint; **dark containers are the brand hue @ 25% translucent** (see §2.3 for the pattern and why).

| Token | Light | Dark | Role / use |
|---|---|---|---|
| `--vs-color-error` | `red-500` `#DC1818` | `red-400` `#F93C3A` | Error signal; dark = brighter fill |
| `--vs-color-on-error` | `white` `#FFFFFF` | `white` `#FFFFFF` | Text/icon on error |
| `--vs-color-error-container` | `red-100` `#FEECEC` | `rgba(220, 24, 24, 0.25)` (red-500 @ 25%) | Error surface; dark = translucent tint (Vince, May 14 2026) |
| `--vs-color-on-error-container` | `red-600` `#9D0706` | `red-300` `#FF7079` | Text on error container |
| `--vs-color-success` | `green-500` `#19AA61` | `green-500` `#19AA61` | Success signal — parity across themes (D5) |
| `--vs-color-on-success` | `white` `#FFFFFF` | `white` `#FFFFFF` | Text on success |
| `--vs-color-success-container` | `green-100` `#E6FFED` | `rgba(0, 132, 66, 0.25)` (green-600 @ 25%) | Success surface; dark = brand-fill tint, source-faithful & consistent with warning/error/info (Vince, June 4 2026) |
| `--vs-color-on-success-container` | `green-600` `#008442` | `green-300` `#85E8A1` | Text on success container |
| `--vs-color-warning` | `orange-400` `#FE894E` | `yellow-400` `#FCD72D` | Warning signal (fill). Light = Orange; dark = Yellow (D1+D2) |
| `--vs-color-on-warning` | `white` `#FFFFFF` | `dark` `#04092C` | On warning fill. Light white is 3.2:1 — UI/graphic only, avoid for body text; dark ink because yellow is too light for white text |
| `--vs-color-warning-container` | `orange-100` `#FFF5F0` | `rgba(252, 215, 45, 0.25)` (yellow-400 @ 25%) | Warning surface; dark = translucent yellow tint, blends with dark canvas |
| `--vs-color-on-warning-container` | `orange-600` `#D54700` | `yellow-300` `#FFE75C` | Text on warning container — 6.5:1 ✓ AA (light) |
| `--vs-color-warning-dark` | `orange-600` `#D54700` | `yellow-300` `#FFE75C` | Warning **text on white**, outline badge fill; dark = light yellow text |
| `--vs-color-warning-line` | `orange-600` `#D54700` | `yellow-400` `#FCD72D` | Warning **OUTLINE + matching label ink** (selectors / outlined warnings) — high-contrast pair in both themes |
| `--vs-color-info` | `cobalt-400` `#277CF4` | `cobalt-400` `#277CF4` | Info signal (fill). ⚠ Shared hex with Rewards "Icon" tier — same raw color, different intent; context disambiguates (alert/banner containers vs tier badges); same ramp so they read as family, not conflict |
| `--vs-color-on-info` | `white` `#FFFFFF` | `white` `#FFFFFF` | On info fill — 4.09:1 (UI/graphic only; pair with icon) |
| `--vs-color-info-container` | `cobalt-100` `#D6E6FD` | `rgba(39, 124, 244, 0.25)` (cobalt-400 @ 25%) | Info surface; dark = translucent tint (Vince, May 14 2026) |
| `--vs-color-on-info-container` | `cobalt-600` `#003B90` | `cobalt-200` `#AFCEFB` | Text on info container — 8.18:1 ✓ AAA (light) |
| `--vs-color-info-dark` | `cobalt-600` `#003B90` | `cobalt-300` `#75AAF6` | Info text on white surfaces |
| `--vs-color-status` | alias → `--vs-color-info` | follows Info's dark overrides automatically | Status signal — ALIASED to Info (Vince, July 7 2026: they must never silently diverge; a future split would re-point these aliases deliberately) |
| `--vs-color-status-dark` | alias → `--vs-color-info-dark` | follows Info | Status text on white |
| `--vs-color-status-light` | alias → `--vs-color-info-container` | follows Info | Status surface |

Contrast summary (light): `red-500` on white ~5.1:1 ✓ AA · `red-600` on red-100 ~8.4:1 ✓ AAA · `green-500` on white ~5.1:1 ✓ AA · `green-600` on green-100 ~7.2:1 ✓ AAA · `orange-400` on white ~3.1:1 (UI only) · `orange-600` on orange-100 ~6.5:1 ✓ AA · `cobalt-400` on white ~4.1:1 (UI only) · `cobalt-600` on cobalt-100 ~8.2:1 ✓ AAA. **Warning/Info main tones are UI-fill colors — for text, use the `*-dark` variants.**

#### 1.4.10 Overlay — scrim, backdrop, image protection, state layers

| Token | Light | Dark | Role / use |
|---|---|---|---|
| `--vs-color-scrim` | `dark-60` `rgba(4,9,44,0.60)` | `rgba(0, 0, 0, 0.70)` | Dialog/sheet backdrop; dark = deeper scrim (content beneath is already dark) |
| `--vs-color-scrim-heavy` | `dark-80` `rgba(4,9,44,0.80)` | ***no dark override*** | Heavy overlay (e.g. media protect) |
| `--vs-color-scrim-light` | `dark-40` `rgba(4,9,44,0.40)` | `rgba(0, 0, 0, 0.50)` | Lighter overlay |
| `--vs-color-image-protect-top` | `dark-0` `#04092C00` | `dark-0` `#04092C00` | Image protection gradient — transparent top stop |
| `--vs-color-image-protect-bottom` | `dark` `#04092C` | `dark` `#04092C` | Image protection gradient — fully opaque bottom stop (event card overlay pattern) |
| `--vs-color-overlay-dark-8` | `dark-10` `#04092C19` | `white-10` `#FFFFFF19` | ~8% state layer — hover on light surface (state layers invert on dark) |
| `--vs-color-overlay-dark-12` | `dark-20` `#04092C33` | `white-20` `#FFFFFF33` | ~12% state layer — focus/pressed on light surface |
| `--vs-color-overlay-white-8` | `white-10` `#FFFFFF19` | `dark-10` `#04092C19` | ~8% state layer — hover on dark surface |
| `--vs-color-overlay-white-12` | `white-20` `#FFFFFF33` | `dark-20` `#04092C33` | ~12% state layer — focus/pressed on dark surface |

#### 1.4.11 Disabled — consistent across all components

| Token | Light | Dark | Role / use |
|---|---|---|---|
| `--vs-color-disabled-content` | `gray-300` `#A0A2B3` | `white-30` `#FFFFFF4C` | Disabled text/icon |
| `--vs-color-disabled-container` | `gray-100` `#EFEFF6` | `white-10` `#FFFFFF19` | Disabled input/button bg |
| `--vs-color-disabled-border` | `gray-200` `#D3D3DC` | `white-20` `#FFFFFF33` | Disabled outline |
| `--vs-color-disabled-content-dark` | `white-30` `#FFFFFF4C` | `white-30` `#FFFFFF4C` | Disabled text on always-dark bg |
| `--vs-color-disabled-container-dark` | `white-10` `#FFFFFF19` | `white-10` `#FFFFFF19` | Disabled container on always-dark bg |

#### 1.4.12 Inverse — reversed surfaces (snackbar, tooltip)

Used when a component must contrast with its surrounding theme: a dark snackbar on a light page, a light tooltip on dark hero. Available in both themes — values flip per theme.

| Token | Light | Dark | Role / use |
|---|---|---|---|
| `--vs-color-inverse-surface` | `dark` `#04092C` | `white` `#FFFFFF` | Inverse surface (dark on light page / light on dark page) |
| `--vs-color-inverse-on-surface` | `white` `#FFFFFF` | `dark` `#04092C` | Text on inverse surface |
| `--vs-color-inverse-primary` | `cobalt-300` `#75AAF6` | `cobalt-500` `#0951B6` | Cobalt accent visible on the inverse surface |

#### 1.4.13 Tags — dedicated tag color system (7 semantic families)

Tags are non-interactive semantic LABELS. They keep all SEVEN original families (Q2-A, May 2026): **Indigo and Cobalt stay SEPARATE for tags** and are NOT collapsed by the Indigo→Cobalt interactive rebrand (which only applies to controls: chips, buttons, inputs).

Four roles per family:

- `-bg` — contained variant fill
- `-on` — contained label + check icon (readable on `-bg`)
- `-border` — outline-variant border + check icon in outline/text variants
- `-label` — label TEXT in outline + text variants

Dark-theme contrast is evaluated against `--vs-color-surface` (`#101435`) — the raised card surface tags sit on — NOT the `#04092C` page canvas (Vince, June 1 2026). Dark fills mix solid light tints (Magenta, Indigo), brand color @ 25% (Success, Error, Cobalt, Warning), and white @ 10% (Inverse).

| Family | Token | Light | Dark |
|---|---|---|---|
| Magenta | `--vs-color-tag-magenta-bg` | `magenta-100` `#FBE5F3` | `magenta-200` `#F7B4DF` (solid light tint) |
| Magenta | `--vs-color-tag-magenta-on` | `magenta-600` `#440C36` | `magenta-600` `#440C36` |
| Magenta | `--vs-color-tag-magenta-border` | `magenta-400` `#CE3197` | `magenta-400` `#CE3197` |
| Magenta | `--vs-color-tag-magenta-label` | `magenta-400` `#CE3197` | `magenta-400` `#CE3197` |
| Indigo | `--vs-color-tag-indigo-bg` | `indigo-200` `#D9D6FD` | `indigo-300` `#A69FE2` (solid light tint) |
| Indigo | `--vs-color-tag-indigo-on` | `indigo-600` `#211A58` | `indigo-600` `#211A58` |
| Indigo | `--vs-color-tag-indigo-border` | `indigo-400` `#5D50CB` | `indigo-400` `#5D50CB` |
| Indigo | `--vs-color-tag-indigo-label` | `indigo-500` `#312784` | `indigo-325` `#9B83F7` (app RNP secondary-dark accent) |
| Success | `--vs-color-tag-success-bg` | `green-100` `#E6FFED` | `rgba(0, 132, 66, 0.25)` (green-600 @ 25%) |
| Success | `--vs-color-tag-success-on` | `green-600` `#008442` | `green-300` `#85E8A1` |
| Success | `--vs-color-tag-success-border` | `green-600` `#008442` | `green-400` `#4AC76D` |
| Success | `--vs-color-tag-success-label` | `green-600` `#008442` | `green-300` `#85E8A1` |
| Error | `--vs-color-tag-error-bg` | `red-100` `#FEECEC` | `rgba(220, 24, 24, 0.25)` (red-500 @ 25%) |
| Error | `--vs-color-tag-error-on` | `red-600` `#9D0706` | `red-300` `#FF7079` |
| Error | `--vs-color-tag-error-border` | `red-500` `#DC1818` | `red-400` `#F93C3A` |
| Error | `--vs-color-tag-error-label` | `red-600` `#9D0706` | `red-300` `#FF7079` |
| Cobalt | `--vs-color-tag-cobalt-bg` | `cobalt-100` `#D6E6FD` | `rgba(39, 124, 244, 0.25)` (cobalt-400 @ 25%) |
| Cobalt | `--vs-color-tag-cobalt-on` | `cobalt-600` `#003B90` | `cobalt-200` `#AFCEFB` |
| Cobalt | `--vs-color-tag-cobalt-border` | `cobalt-400` `#277CF4` | `cobalt-400` `#277CF4` |
| Cobalt | `--vs-color-tag-cobalt-label` | `cobalt-600` `#003B90` | `cobalt-200` `#AFCEFB` |
| Inverse (Dark) | `--vs-color-tag-inverse-bg` | `rgba(4, 9, 44, 0.10)` (`#04092C` @ 10%) | `rgba(255, 255, 255, 0.10)` (white @ 10%) |
| Inverse (Dark) | `--vs-color-tag-inverse-on` | `dark` `#04092C` | `white` `#FFFFFF` |
| Inverse (Dark) | `--vs-color-tag-inverse-border` | `dark` `#04092C` | `white` `#FFFFFF` |
| Inverse (Dark) | `--vs-color-tag-inverse-label` | `dark` `#04092C` | `white` `#FFFFFF` |
| Warning | `--vs-color-tag-warning-bg` | `orange-200` `#FFD5C0` | `rgba(252, 215, 45, 0.25)` (yellow-400 @ 25%) |
| Warning | `--vs-color-tag-warning-on` | `orange-600` `#D54700` | `yellow-300` `#FFE75C` |
| Warning | `--vs-color-tag-warning-border` | `orange-600` `#D54700` | `yellow-400` `#FCD72D` |
| Warning | `--vs-color-tag-warning-label` | `orange-600` `#D54700` | `yellow-300` `#FFE75C` (7.65:1 on `#101435` ✓ AA) |

#### 1.4.14 Link

| Token | Light | Dark | Role / use |
|---|---|---|---|
| `--vs-color-link` | `cobalt-450` `#1C6CDC` | `cobalt-300` `#75AAF6` | Link on light (matches primary); dark = legible on dark |
| `--vs-color-link-hover` | `cobalt-600` `#003B90` | `cobalt-200` `#AFCEFB` | Link hover; dark = lighter on hover |
| `--vs-color-link-visited` | `cobalt-500` `#0951B6` | `indigo-300` `#A69FE2` | Visited; dark = purple-tinted visited |
| `--vs-color-link-on-dark` | `cobalt-300` `#75AAF6` | `cobalt-300` `#75AAF6` | Link on dark surface (same on dark-on-dark) |

#### 1.4.15 Tooltip

| Token | Light | Dark | Role / use |
|---|---|---|---|
| `--vs-color-tooltip-surface` | `indigo-600` `#211A58` | `indigo-450` `#4038A6` | Message tooltip bubble. Map tooltip uses `--vs-dark-1` directly (theme-independent navy) |

#### 1.4.16 Shadow

| Token | Light | Dark | Role / use |
|---|---|---|---|
| `--vs-color-shadow` | `#04092C` (Gray-6 / Dark Navy) | `rgba(255, 255, 255, 0.10)` | System shadow/scrim ink (canonical; resolved 2026-04-22 eye test, see `elevation-tokens.md`). Elevation recipes apply their own alpha over this ink. Dark: white @ 10% per Vince May 14 2026 — dark navy shadows disappear on the dark canvas; Material-3-style subtle white glow instead. NOTE: the light `--vs-elev-*` recipes and the dark override set their shadow color directly (not via `var(--vs-color-shadow)`); this token is the ink for any component that references it directly + signals the dark intent |

#### 1.4.17 Highlight gradient (foundation — theme-independent)

| Token | Value | Role / use |
|---|---|---|
| `--vs-highlight-from` | `#374EF3` (vivid blue) | Gradient start endpoint |
| `--vs-highlight-to` | `#F33FC0` (vivid pink-magenta) | Gradient end endpoint |
| `--vs-gradient-highlight` | `linear-gradient(90deg, var(--vs-highlight-from), var(--vs-highlight-to))` | Selected-state accent (e.g. Seat Listing `--highlight` 2px border). **ACCENT USE ONLY** — never a fill on a solid background. Theme-independent |

**Frame-recipe note (Vince, July 8 2026):** this gradient is also the documented **example paint** for the shared framed-container recipe — `shared/marketing-frame.md` (marketing-first "highlight frame"; parameterized `--vs-frame-paint` slot). It is **one valid paint among others** — other brand gradients or solid brand-color tokens plug into the same slot — never the recipe's hardcoded or only permitted paint. The Seat Listing `--highlight` selected-state binding above stays exactly as spec'd (`app/components-seat-listing.md`).

### 1.5 Reference CSS — copy-paste (`:root` + `[data-theme="dark"]`)

The authoritative semantic-layer definitions. Comments are normative.

```css
:root {

  /* ============================================================
     PRIMARY — Cobalt (interactive controls)
     Used for: primary CTAs, active states, focus rings, links,
               selected states, interactive UI controls
     Replaces: magenta-400 (#CE3197) as of April 2026 rebrand
     ============================================================ */

  --vs-color-primary:              var(--vs-cobalt-450);  /* #1C6CDC */
  --vs-color-on-primary:           var(--vs-white);       /* #FFFFFF — 4.97:1 ✓ AA */
  --vs-color-primary-container:    var(--vs-cobalt-100);  /* #D6E6FD — tonal chip/tag/button bg */
  --vs-color-on-primary-container: var(--vs-cobalt-600);  /* #003B90 — 8.18:1 ✓ AAA */
  --vs-color-primary-container-pressed: var(--vs-cobalt-200);  /* #AFCEFB — pressed fill for container-model interaction (web Secondary button pressed — Vince, July 9 2026); on-primary-container ink 6.43:1 ✓ AA */
  --vs-color-primary-tint:         rgba(39, 124, 244, 0.25);  /* cobalt-400 @ 25% — interactive cobalt tint on DARK CHROME (.vs-surface-dark islands), e.g. web Secondary white-stroke hover (Vince, July 9 2026); theme-independent, no dark override */
  --vs-color-primary-dim:          var(--vs-cobalt-300);  /* #75AAF6 — soft cobalt tint */
  --vs-color-primary-dark:         var(--vs-cobalt-500);  /* #0951B6 — darker-cobalt hover stop for the PRIMARY (filled) button's own primary-filled bg — NOT a general button-hover (re-scoped July 9 2026; Secondary hover = primary-container); 7.33:1 on white */
  --vs-color-primary-darker:       var(--vs-cobalt-600);  /* #003B90 — pressed on primary bg */

  /* Contrast ratios:
     --vs-color-on-primary (#FFF) on --vs-color-primary (#1C6CDC):                       4.97:1 ✓ AA
     --vs-color-on-primary-container (#003B90) on --vs-color-primary-container:          8.18:1 ✓ AAA
     --vs-color-on-primary-container (#003B90) on --vs-color-primary-container-pressed:  6.43:1 ✓ AA */


  /* ============================================================
     SECONDARY — Magenta (brand expression)
     Used for: marketing surfaces, brand moments, promotional highlights,
               logo context, brand-forward editorial elements
     Note: Magenta is NOT used for interactive controls or CTAs.
           It is a brand expression color, not an action color.
     ============================================================ */

  --vs-color-secondary:              var(--vs-magenta-400);  /* #CE3197 */
  --vs-color-on-secondary:           var(--vs-white);        /* #FFFFFF — 4.66:1 ✓ AA */
  --vs-color-secondary-container:    var(--vs-magenta-100);  /* #FBE5F3 — light magenta surface */
  --vs-color-on-secondary-container: var(--vs-magenta-500);  /* #8F1564 — 7.16:1 ✓ AAA (Vince, June 5 2026) */
  --vs-color-secondary-dim:          var(--vs-magenta-300);  /* #E07BBD — soft magenta tint */
  --vs-color-secondary-dark:         var(--vs-magenta-500);  /* #8F1564 — deeper magenta */
  --vs-color-secondary-darker:       var(--vs-magenta-600);  /* #440C36 */

  /* Contrast ratios:
     --vs-color-on-secondary (#FFF) on --vs-color-secondary (#CE3197):                4.66:1 ✓ AA
     --vs-color-on-secondary-container (#8F1564) on --vs-color-secondary-container:   7.16:1 ✓ AAA */


  /* ============================================================
     ACCENT — Teal (complementary brand accent)
     Used for: secondary chips, supporting accents, complementary
               decorative elements, data visualization accent
     ============================================================ */

  --vs-color-accent:              var(--vs-teal-400);   /* #13BDC3 */
  --vs-color-on-accent:           var(--vs-dark);       /* #04092C — 8.5:1 ✓ AAA (teal is too light for white text) */
  --vs-color-accent-container:    var(--vs-teal-100);   /* #DAFAFB */
  --vs-color-on-accent-container: var(--vs-teal-600);   /* #086E88 — 5.1:1 ✓ AA */
  --vs-color-accent-dim:          var(--vs-teal-300);   /* #78E4E8 */
  --vs-color-accent-dark:         var(--vs-teal-500);   /* #1C94A5 */

  /* ⚠ Note: --vs-color-accent (#13BDC3) must NEVER be used as text on white.
     Teal on white is only ~2.0:1 — not readable. Use --vs-color-accent-dark
     or --vs-color-accent-container for readable teal-adjacent contexts. */


  /* ============================================================
     BRAND TRUST — Indigo (Buyer Guarantee / trust surfaces)
     Used for: guarantee seal, trust badges, rewards tier levels,
               editorial trust elements
     Unchanged by rebrand.
     ============================================================ */

  --vs-color-trust:              var(--vs-indigo-400);   /* #5D50CB */
  --vs-color-on-trust:           var(--vs-white);        /* #FFFFFF — 4.7:1 ✓ AA */
  --vs-color-trust-container:    var(--vs-indigo-100);   /* #F2F0FF */
  --vs-color-on-trust-container: var(--vs-indigo-600);   /* #211A58 — 9.0:1 ✓ AAA */
  --vs-color-trust-dark:         var(--vs-indigo-500);   /* #312784 */


  /* ============================================================
     HIGHLIGHT — semantic alias for Teal/Accent (v1.3 — May 2026)
     ────────────────────────────────────────────────────────────
     Same hex stack as Accent. Different semantic name for usage
     contexts where "highlight" is the right read (rewards
     promotion, content emphasis, callouts). Material-style naming
     for the third brand-color slot — kept distinct from Accent so
     intent is legible in component code.

     Vince confirmed Highlight uses Teal, May 14 2026.
     ============================================================ */

  --vs-color-highlight:              var(--vs-teal-400);   /* #13BDC3 — same as accent */
  --vs-color-on-highlight:           var(--vs-dark);       /* #04092C — dark ink (teal too light for white) */
  --vs-color-highlight-container:    var(--vs-teal-600);   /* #086E88 — deep teal tonal */
  --vs-color-on-highlight-container: var(--vs-teal-300);   /* #78E4E8 — light teal text on deep tonal */
  --vs-color-highlight-dark:         var(--vs-teal-500);   /* #1C94A5 */


  /* ============================================================
     SURFACE — Page and component backgrounds
     The VS surface system uses a 4-level light hierarchy.
     Surfaces are always lighter than the content on them.
     ============================================================ */

  /* Light surfaces (standard product UI) */
  --vs-color-background:          var(--vs-gray-100);     /* #EFEFF6 — neutral page canvas (app screens: Ticket Tab list bg). Cards (surface-bright) lift off it. Dark = #101435. Distinct from surface-variant (Checkout canvas, dark #04092C). (July 1 2026) */
  --vs-color-surface:             var(--vs-white);        /* #FFFFFF — default card / panel bg */
  --vs-color-surface-dim:         var(--vs-gray-50);      /* #F6F6FB — muted surface, recessed panels */
  --vs-color-surface-container:   var(--vs-gray-100);     /* #EFEFF6 — input bg, inset surfaces, pill chips */
  --vs-color-surface-container-low: #F8F8FB;              /* Hover tint between white and surface-container — bespoke step (not a gray ramp value); used 24× in contact sheet */
  --vs-color-surface-variant:     var(--vs-gray-100);     /* #EFEFF6 — neutral-variant canvas: page bg behind elevated cards (Checkout 2.0), alternate card bg, table row tint */
  --vs-color-surface-bright:      var(--vs-white);        /* #FFFFFF — elevated modal / dialog surface */

  /* Dark surfaces (nav, footer, hero, marketing) */
  --vs-color-surface-dark:        var(--vs-dark);         /* #04092C — dark canvas */
  --vs-color-surface-dark-dim:    var(--vs-indigo-600);   /* #211A58 — slightly lifted dark surface */
  --vs-color-surface-dark-raised: var(--vs-indigo-500);   /* #312784 — elevated dark card */

  /* On-surface text and icons */
  --vs-color-on-surface:          var(--vs-gray-700);     /* #04092C = --vs-dark — default text/icon color on light surfaces (type uses on-surface). (repointed gray-600→gray-700 July 1 2026 when #04092C re-slotted to gray-700; color unchanged) */
  --vs-color-on-surface-2:        var(--vs-gray-500);     /* #474B5E — secondary text */
  --vs-color-on-surface-3:        var(--vs-gray-400);     /* #717488 — tertiary / helper text */
  --vs-color-on-surface-4:        var(--vs-gray-300);     /* #A0A2B3 — placeholder text */
  --vs-color-on-surface-dark:     var(--vs-white);        /* #FFFFFF — primary text on dark surfaces */
  --vs-color-on-surface-dark-2:   var(--vs-white-70);     /* rgba(255,255,255,0.70) — secondary on dark */
  --vs-color-on-surface-dark-3:   var(--vs-white-50);     /* rgba(255,255,255,0.50) — tertiary on dark */
  --vs-color-on-surface-variant:  var(--vs-gray-500);     /* #474B5E — text on surface-variant bg */


  /* ============================================================
     OUTLINE — Borders and dividers
     ============================================================ */

  --vs-color-outline:         var(--vs-gray-200);         /* #D3D3DC — standard border */
  --vs-color-outline-variant: var(--vs-gray-100);         /* #EFEFF6 — subtle divider, muted border */
  --vs-color-outline-focus:   var(--vs-cobalt-450);       /* #1C6CDC — focus ring (new cobalt primary) */
  --vs-color-outline-error:   var(--vs-red-500);          /* #DC1818 — error border on inputs */


  /* ============================================================
     FUNCTIONAL — Error, Success, Warning, Info
     Each has: base · on-base · container · on-container
     ============================================================ */

  /* Error — Red */
  --vs-color-error:              var(--vs-red-500);    /* #DC1818 */
  --vs-color-on-error:           var(--vs-white);      /* #FFFFFF */
  --vs-color-error-container:    var(--vs-red-100);    /* #FEECEC */
  --vs-color-on-error-container: var(--vs-red-600);    /* #9D0706 */

  /* Success — Green */
  --vs-color-success:              var(--vs-green-500);  /* #19AA61 */
  --vs-color-on-success:           var(--vs-white);      /* #FFFFFF */
  --vs-color-success-container:    var(--vs-green-100);  /* #E6FFED */
  --vs-color-on-success-container: var(--vs-green-600);  /* #008442 */

  /* Warning — Orange (v1.2: was Yellow 600) */
  --vs-color-warning:              var(--vs-orange-400); /* #FE894E */
  --vs-color-on-warning:           var(--vs-white);      /* #FFFFFF — 3.2:1 (UI/graphic only; avoid for body text) */
  --vs-color-warning-container:    var(--vs-orange-100); /* #FFF5F0 */
  --vs-color-on-warning-container: var(--vs-orange-600); /* #D54700 — 6.5:1 on warning-container ✓ AA */
  --vs-color-warning-dark:         var(--vs-orange-600); /* #D54700 — warning text on white, outline badge fill */
  --vs-color-warning-line:         var(--vs-orange-600); /* #D54700 — warning OUTLINE + matching label ink (selectors / outlined warnings); high-contrast pair, dark = yellow-400 (#FCD72D) */

  /* Info — Cobalt 400 (v1.2: was Cobalt 500) */
  /* ⚠ Shared hex with Rewards "Icon" tier (#277CF4). Same raw color, different intent.
     Context disambiguates: Info appears in alert/banner containers; Icon appears in tier
     badges. Keep them in the same ramp so they read as family, not conflict. */
  --vs-color-info:              var(--vs-cobalt-400);  /* #277CF4 */
  --vs-color-on-info:           var(--vs-white);       /* #FFFFFF — 4.09:1 (UI/graphic only; pair with icon) */
  --vs-color-info-container:    var(--vs-cobalt-100);  /* #D6E6FD */
  --vs-color-on-info-container: var(--vs-cobalt-600);  /* #003B90 — 8.18:1 ✓ AAA */
  --vs-color-info-dark:         var(--vs-cobalt-600);  /* #003B90 — info text on white surfaces */

  /* Status — a SEPARATE family that holds the same cobalt values as Info today.
     Kept distinct so the two semantic roles can diverge later without a rename.
     (Vince directive, June 5 2026.) */
  --vs-color-status:        var(--vs-color-info);            /* ALIAS of Info (Vince, July 7 2026) — can never diverge; re-themes with Info in dark */
  --vs-color-status-dark:   var(--vs-color-info-dark);       /* alias */
  --vs-color-status-light:  var(--vs-color-info-container);  /* alias */

  /* Contrast ratios:
     red-500 on white: ~5.1:1 ✓ AA             | red-600 on red-100: ~8.4:1 ✓ AAA
     green-500 on white: ~5.1:1 ✓ AA           | green-600 on green-100: ~7.2:1 ✓ AAA
     orange-400 on white: ~3.1:1 (UI only)     | orange-600 on orange-100: ~6.5:1 ✓ AA
     cobalt-400 on white: ~4.1:1 (UI only)     | cobalt-600 on cobalt-100: ~8.2:1 ✓ AAA
     Warning/Info main tones are UI-fill colors — for text, use *-dark variants. */


  /* ============================================================
     OVERLAY — Scrim, backdrop, and image protection
     ============================================================ */

  --vs-color-scrim:               var(--vs-dark-60);    /* rgba(4,9,44,0.60) — dialog backdrop */
  --vs-color-scrim-heavy:         var(--vs-dark-80);    /* rgba(4,9,44,0.80) — heavy overlay (e.g. media protect) */
  --vs-color-scrim-light:         var(--vs-dark-40);    /* rgba(4,9,44,0.40) — lighter overlay */

  /* Image protection gradient — event card overlay pattern */
  --vs-color-image-protect-top:    var(--vs-dark-0);    /* transparent */
  --vs-color-image-protect-bottom: var(--vs-dark);      /* #04092C fully opaque */

  /* Generic alpha overlays for state layers */
  --vs-color-overlay-dark-8:   var(--vs-dark-10);   /* ~8% — hover on light surface */
  --vs-color-overlay-dark-12:  var(--vs-dark-20);   /* ~12% — focus/pressed on light surface */
  --vs-color-overlay-white-8:  var(--vs-white-10);  /* ~8% — hover on dark surface */
  --vs-color-overlay-white-12: var(--vs-white-20);  /* ~12% — focus/pressed on dark surface */


  /* ============================================================
     DISABLED — Consistent across all components
     ============================================================ */

  --vs-color-disabled-content:   var(--vs-gray-300);    /* #A0A2B3 — disabled text/icon */
  --vs-color-disabled-container: var(--vs-gray-100);    /* #EFEFF6 — disabled input/button bg */
  --vs-color-disabled-border:    var(--vs-gray-200);    /* #D3D3DC — disabled outline */

  --vs-color-disabled-content-dark:   var(--vs-white-30);  /* disabled text on dark bg */
  --vs-color-disabled-container-dark: var(--vs-white-10);  /* disabled container on dark bg */


  /* ============================================================
     INVERSE — Reversed surfaces (snackbar, tooltip)
     Used when a component must contrast with its surrounding theme:
     a dark snackbar on a light page, a light tooltip on dark hero.
     Available in both themes — values flip per theme.
     ============================================================ */

  --vs-color-inverse-surface:    var(--vs-dark);          /* #04092C — dark surface on light page */
  --vs-color-inverse-on-surface: var(--vs-white);         /* #FFFFFF — text on inverse surface */
  --vs-color-inverse-primary:    var(--vs-cobalt-300);    /* #75AAF6 — cobalt accent visible on dark inverse */


  /* ============================================================
     TAGS — Dedicated tag color system (7 semantic families)
     ------------------------------------------------------------
     Tags are non-interactive semantic LABELS. They keep all SEVEN
     original families (Q2-A, May 2026): Indigo and Cobalt stay
     SEPARATE for tags and are NOT collapsed by the Indigo→Cobalt
     interactive rebrand (which only applies to controls: chips,
     buttons, inputs).

     Four roles per family:
       -bg      contained variant fill
       -on      contained label + check icon (readable on -bg)
       -border  outline-variant border + check icon in outline/text
       -label   label TEXT in outline + text variants

     Dark-theme contrast is evaluated against
     --vs-color-surface (#101435) — the raised card surface tags sit
     on — NOT the #04092C page canvas. (Vince, June 1 2026.)
     ============================================================ */

  /* Magenta */
  --vs-color-tag-magenta-bg:     var(--vs-magenta-100);  /* #FBE5F3 */
  --vs-color-tag-magenta-on:     var(--vs-magenta-600);  /* #440C36 */
  --vs-color-tag-magenta-border: var(--vs-magenta-400);  /* #CE3197 */
  --vs-color-tag-magenta-label:  var(--vs-magenta-400);  /* #CE3197 */

  /* Indigo */
  --vs-color-tag-indigo-bg:      var(--vs-indigo-200);   /* #D9D6FD */
  --vs-color-tag-indigo-on:      var(--vs-indigo-600);   /* #211A58 */
  --vs-color-tag-indigo-border:  var(--vs-indigo-400);   /* #5D50CB */
  --vs-color-tag-indigo-label:   var(--vs-indigo-500);   /* #312784 */

  /* Success */
  --vs-color-tag-success-bg:     var(--vs-green-100);    /* #E6FFED */
  --vs-color-tag-success-on:     var(--vs-green-600);    /* #008442 */
  --vs-color-tag-success-border: var(--vs-green-600);    /* #008442 */
  --vs-color-tag-success-label:  var(--vs-green-600);    /* #008442 */

  /* Error */
  --vs-color-tag-error-bg:       var(--vs-red-100);      /* #FEECEC */
  --vs-color-tag-error-on:       var(--vs-red-600);      /* #9D0706 */
  --vs-color-tag-error-border:   var(--vs-red-500);      /* #DC1818 */
  --vs-color-tag-error-label:    var(--vs-red-600);      /* #9D0706 */

  /* Cobalt */
  --vs-color-tag-cobalt-bg:      var(--vs-cobalt-100);   /* #D6E6FD */
  --vs-color-tag-cobalt-on:      var(--vs-cobalt-600);   /* #003B90 */
  --vs-color-tag-cobalt-border:  var(--vs-cobalt-400);   /* #277CF4 */
  --vs-color-tag-cobalt-label:   var(--vs-cobalt-600);   /* #003B90 */

  /* Inverse (Dark) — monochrome; bg is a 10% tint of the ink */
  --vs-color-tag-inverse-bg:     rgba(4, 9, 44, 0.10);   /* #04092C @ 10% */
  --vs-color-tag-inverse-on:     var(--vs-dark);         /* #04092C */
  --vs-color-tag-inverse-border: var(--vs-dark);         /* #04092C */
  --vs-color-tag-inverse-label:  var(--vs-dark);         /* #04092C */

  /* Warning */
  --vs-color-tag-warning-bg:     var(--vs-orange-200);   /* #FFD5C0 */
  --vs-color-tag-warning-on:     var(--vs-orange-600);   /* #D54700 */
  --vs-color-tag-warning-border: var(--vs-orange-600);   /* #D54700 */
  --vs-color-tag-warning-label:  var(--vs-orange-600);   /* #D54700 */


  /* ============================================================
     LINK
     ============================================================ */

  --vs-color-link:         var(--vs-cobalt-450);  /* #1C6CDC — link on light (matches new primary) */
  --vs-color-link-hover:   var(--vs-cobalt-600);  /* #003B90 — link hover */
  --vs-color-link-visited: var(--vs-cobalt-500);  /* #0951B6 — visited */
  --vs-color-link-on-dark: var(--vs-cobalt-300);  /* #75AAF6 — link on dark surface */

  /* ── Tooltip ──────────────────────────────────────────────── */
  --vs-color-tooltip-surface: var(--vs-indigo-600);  /* #211A58 — message tooltip bubble (light). Map tooltip uses --vs-dark-1 directly (theme-independent navy). */


  /* ============================================================
     SHADOW
     ============================================================ */

  --vs-color-shadow: #04092C; /* Gray-6 / Dark Navy — system shadow/scrim ink (canonical; resolved 2026-04-22 eye test, see elevation-tokens.md). Elevation recipes apply their own alpha over this ink. */

}


/* ================================================================
   DARK THEME — applied via [data-theme="dark"] on <body> or any
   subtree. Same semantic names; different resolved values. The
   single-namespace model means components never write theme-aware
   CSS; they just reference --vs-color-* and the theme attribute
   determines what each token resolves to.

   Use this theme on the React Native app (default), on web pages
   the user opts into dark, or inside any dark-surface region
   (the data-theme="dark" attribute on that region's wrapper) to
   localize a dark island.
   ================================================================ */

[data-theme="dark"] {

  /* ── Surfaces — flipped from light hierarchy ─────────────────── */
  --vs-color-background:          var(--vs-gray-600);          /* #101435 — neutral page canvas (dark). App screens (Ticket Tab) list bg; surface-bright #242947 cards lift off it. Distinct from surface-variant (#04092C, Checkout canvas). (July 1 2026) */
  --vs-color-surface:              var(--vs-dark-1);           /* #101435 — default card / panel bg */
  --vs-color-surface-dim:          var(--vs-dark);             /* #04092C — recessed (same as canvas) */
  --vs-color-surface-container:    var(--vs-dark-2);           /* #242947 — input bg, inset surfaces */
  --vs-color-surface-container-low: var(--vs-dark-2);          /* #242947 — hover tint; promoted from the app sheet (Vince, July 7 2026) */
  --vs-color-surface-variant:      var(--vs-dark);             /* #04092C — neutral-variant canvas: dark equiv of light #EFEFF6 (page bg behind cards on Checkout 2.0). Was indigo-600 #211A58 (unused); re-themed June 25 2026 so the Checkout canvas reads as a recessed band beneath surface-bright cards. */
  --vs-color-surface-bright:       var(--vs-dark-2);           /* #242947 — elevated modal bg */
  /* Light-surface aliases (kept for any component that uses the
     "always dark" tokens; on dark theme these stay dark for
     consistency with hero/nav/footer regions). */
  --vs-color-surface-dark:         var(--vs-dark);             /* unchanged in dark theme */
  --vs-color-surface-dark-dim:     var(--vs-indigo-600);       /* unchanged */
  --vs-color-surface-dark-raised:  var(--vs-indigo-500);       /* unchanged */

  /* ── On-surface text and icons — inverted ────────────────────── */
  --vs-color-on-surface:          var(--vs-white);              /* primary ink */
  --vs-color-on-surface-2:        var(--vs-white-70);           /* secondary text */
  --vs-color-on-surface-3:        var(--vs-white-50);           /* tertiary / helper */
  --vs-color-on-surface-4:        var(--vs-white-30);           /* placeholder */
  --vs-color-on-surface-variant:  var(--vs-white-70);
  /* On-dark family stays the same (still on dark) */
  --vs-color-on-surface-dark:     var(--vs-white);
  --vs-color-on-surface-dark-2:   var(--vs-white-70);
  --vs-color-on-surface-dark-3:   var(--vs-white-50);

  /* ── Primary — brighter Cobalt for dark canvas ──────────────── */
  --vs-color-primary:              var(--vs-cobalt-400);       /* #277CF4 — 4.1:1 on dark, brand-coherent */
  --vs-color-on-primary:           var(--vs-white);            /* #FFFFFF */
  --vs-color-primary-container:    var(--vs-cobalt-600);       /* #003B90 — deep tonal on dark */
  --vs-color-on-primary-container: var(--vs-cobalt-200, #AFCEFB); /* light cobalt text on deep tonal */
  --vs-color-primary-container-pressed: var(--vs-cobalt-500); /* #0951B6 — pressed stop adjacent to the cobalt-600 dark container (file convention: cobalt-500 is the dark interaction stop, same as primary-dark); on-primary-container ink 4.55:1 ✓ AA */
  /* --vs-color-primary-tint: intentionally NO dark override — dark-chrome token, theme-independent (resolves cobalt-400 @ 25% in both themes) */
  --vs-color-primary-dim:          var(--vs-cobalt-300);       /* #75AAF6 — soft cobalt tint */
  --vs-color-primary-dark:         var(--vs-cobalt-500);       /* #0951B6 — hover/pressed (darker than fill) */
  --vs-color-primary-darker:       var(--vs-cobalt-600);       /* #003B90 */

  /* ── Secondary — Magenta on dark ────────────────────────────── */
  --vs-color-secondary:              var(--vs-magenta-400);    /* #CE3197 */
  --vs-color-on-secondary:           var(--vs-white);
  --vs-color-secondary-container:    var(--vs-magenta-600);    /* #440C36 — deep magenta tonal */
  --vs-color-on-secondary-container: var(--vs-magenta-200);    /* #F7B4DF — NEW: light magenta text */
  --vs-color-secondary-dim:          var(--vs-magenta-300);
  --vs-color-secondary-dark:         var(--vs-magenta-500);
  --vs-color-secondary-darker:       var(--vs-magenta-600);

  /* ── Accent — Teal on dark ──────────────────────────────────── */
  --vs-color-accent:              var(--vs-teal-400);          /* #13BDC3 — pops on dark */
  --vs-color-on-accent:           var(--vs-dark);              /* dark ink stays dark (teal is too light for white text) */
  --vs-color-accent-container:    var(--vs-teal-600);          /* #086E88 — deep teal tonal */
  --vs-color-on-accent-container: var(--vs-teal-300);          /* #78E4E8 — light teal text on deep tonal */
  --vs-color-accent-dim:          var(--vs-teal-300);
  --vs-color-accent-dark:         var(--vs-teal-500);

  /* ── Brand Trust — Indigo on dark (D4 resolved: reuse existing indigo-350) ─ */
  --vs-color-trust:              var(--vs-indigo-350);          /* #8477D9 — existing supporting tint, legible on dark */
  --vs-color-on-trust:           var(--vs-white);               /* indigo-350 is dark enough for white text */
  --vs-color-trust-container:    var(--vs-indigo-500);          /* #312784 — deep tonal */
  --vs-color-on-trust-container: var(--vs-indigo-300);          /* #A69FE2 — light indigo text */
  --vs-color-trust-dark:         var(--vs-indigo-450, #4038A6);

  /* ── Highlight — same Teal stack as Accent (alias) ─────────── */
  --vs-color-highlight:              var(--vs-teal-400);        /* #13BDC3 */
  --vs-color-on-highlight:           var(--vs-dark-1);          /* #101435 — slightly raised dark */
  --vs-color-highlight-container:    var(--vs-teal-600);        /* #086E88 */
  --vs-color-on-highlight-container: var(--vs-teal-300);        /* #78E4E8 */

  /* ── Outline — alpha-on-white style ─────────────────────────── */
  --vs-color-outline:         var(--vs-white-30);              /* 30% white — standard border on dark */
  --vs-color-outline-variant: var(--vs-white-10);              /* 10% white — subtle divider */
  --vs-color-outline-focus:   var(--vs-cobalt-300);            /* #75AAF6 — focus ring on dark */
  --vs-color-outline-error:   var(--vs-red-400, #F93C3A);      /* NEW: brighter red border */

  /* ── Error — brighter fill for dark canvas; container is translucent @25% ── */
  --vs-color-error:              var(--vs-red-400, #F93C3A);          /* brighter fill */
  --vs-color-on-error:           var(--vs-white);
  --vs-color-error-container:    rgba(220, 24, 24, 0.25);             /* red-500 @ 25% — translucent red tint per Vince May 14 */
  --vs-color-on-error-container: var(--vs-red-300, #FF7079);          /* light red text reads on the translucent tint */

  /* ── Success — parity fill; container is translucent green-600 (#008442) @25% ── */
  --vs-color-success:              var(--vs-green-500);                /* #19AA61 — parity across themes */
  --vs-color-on-success:           var(--vs-white);                    /* white text on green-500 */
  --vs-color-success-container:    rgba(0, 132, 66, 0.25);             /* #008442 (green-600) @ 25% — brand-fill tint, source-faithful & consistent with warning/error/info (Vince, June 4 2026) */
  --vs-color-on-success-container: var(--vs-green-300);                /* #85E8A1 — light green text on the translucent tint */

  /* ── Warning — Yellow family in dark theme (D1+D2 resolved May 2026) ───────
     Light theme uses Orange (orange-400 fill, orange-100 container).
     Dark theme switches to Yellow (yellow-400 fill, yellow-700 container).
     The signal stays "alertable" — high-energy fill, low-saturation deep
     container. Yellow reads brighter on near-black than Orange does. ── */
  --vs-color-warning:              var(--vs-yellow-400);              /* #FCD72D — fill */
  --vs-color-on-warning:           var(--vs-dark);                    /* dark ink — yellow is too light for white text */
  --vs-color-warning-container:    rgba(252, 215, 45, 0.25);          /* yellow-400 @ 25% — translucent yellow tint, blends with dark canvas */
  --vs-color-on-warning-container: var(--vs-yellow-300);              /* #FFE75C — bright yellow text reads on the translucent tint */
  --vs-color-warning-dark:         var(--vs-yellow-300);              /* light yellow text on white-text contexts */
  --vs-color-warning-line:         var(--vs-yellow-400);              /* #FCD72D — warning OUTLINE + matching label ink (selectors); dark counterpart of the orange-600 light value */

  /* ── Info — Cobalt-400 fill; container is translucent @25% ─── */
  --vs-color-info:              var(--vs-cobalt-400);                  /* #277CF4 — same fill as light */
  --vs-color-on-info:           var(--vs-white);
  --vs-color-info-container:    rgba(39, 124, 244, 0.25);              /* cobalt-400 @ 25% per Vince May 14 */
  --vs-color-on-info-container: var(--vs-cobalt-200, #AFCEFB);         /* light cobalt text on translucent tint */
  --vs-color-info-dark:         var(--vs-cobalt-300);

  /* ── Overlay — same scrim ink, sometimes heavier on dark ──── */
  --vs-color-scrim:                 rgba(0, 0, 0, 0.70);       /* deeper scrim — content beneath is already dark */
  --vs-color-scrim-light:           rgba(0, 0, 0, 0.50);
  --vs-color-image-protect-top:     var(--vs-dark-0);
  --vs-color-image-protect-bottom:  var(--vs-dark);
  --vs-color-overlay-dark-8:        var(--vs-white-10);        /* state layers invert on dark */
  --vs-color-overlay-dark-12:       var(--vs-white-20);
  --vs-color-overlay-white-8:       var(--vs-dark-10);
  --vs-color-overlay-white-12:      var(--vs-dark-20);

  /* ── Disabled — alpha-on-white pattern ───────────────────────── */
  --vs-color-disabled-content:   var(--vs-white-30);
  --vs-color-disabled-container: var(--vs-white-10);
  --vs-color-disabled-border:    var(--vs-white-20);
  --vs-color-disabled-content-dark:   var(--vs-white-30);
  --vs-color-disabled-container-dark: var(--vs-white-10);

  /* ── Inverse — flipped from light theme ─────────────────────── */
  --vs-color-inverse-surface:    var(--vs-white);              /* light surface for snackbar/tooltip on dark */
  --vs-color-inverse-on-surface: var(--vs-dark);
  --vs-color-inverse-primary:    var(--vs-cobalt-500);         /* #0951B6 — cobalt on inverse light */

  /* ── Link ──────────────────────────────────────────────────── */
  --vs-color-link:         var(--vs-cobalt-300);               /* #75AAF6 — legible on dark */
  --vs-color-link-hover:   var(--vs-cobalt-200, #AFCEFB);      /* lighter on hover */
  --vs-color-link-visited: var(--vs-indigo-300);               /* #A69FE2 — purple-tinted visited */
  --vs-color-link-on-dark: var(--vs-cobalt-300);               /* same on dark-on-dark */

  /* ── Tooltip ──────────────────────────────────────────────── */
  --vs-color-tooltip-surface: var(--vs-indigo-450);            /* #4038A6 — message tooltip bubble (dark) */

  /* ── Shadow — white @ 10% per Vince May 14, 2026.
     Dark navy shadows disappear against the dark canvas. Material 3 dark
     theme commonly raises surfaces via a subtle WHITE overlay/glow rather
     than the classical drop shadow. White @ 10% is the dark-theme shadow ink.
     NOTE: the light --vs-elev-* recipes and the dark override below set their
     shadow color directly (not via var(--vs-color-shadow)); this token is the
     ink for any component that references it directly + signals the dark intent. ── */
  --vs-color-shadow: rgba(255, 255, 255, 0.10);

  /* ── Tags — dedicated 7-family system. Contrast tested against
     --vs-color-surface (#101435). Magenta + Indigo use SOLID light
     tints; Success / Error / Cobalt / Warning use their brand color
     @ 25%; Inverse is white @ 10%. ── */

  /* Magenta — solid light tint */
  --vs-color-tag-magenta-bg:     var(--vs-magenta-200);   /* #F7B4DF */
  --vs-color-tag-magenta-on:     var(--vs-magenta-600);   /* #440C36 */
  --vs-color-tag-magenta-border: var(--vs-magenta-400);   /* #CE3197 */
  --vs-color-tag-magenta-label:  var(--vs-magenta-400);   /* #CE3197 */

  /* Indigo — solid light tint */
  --vs-color-tag-indigo-bg:      var(--vs-indigo-300);    /* #A69FE2 */
  --vs-color-tag-indigo-on:      var(--vs-indigo-600);    /* #211A58 */
  --vs-color-tag-indigo-border:  var(--vs-indigo-400);    /* #5D50CB */
  --vs-color-tag-indigo-label:   var(--vs-indigo-325);    /* #9B83F7 — app RNP secondary-dark accent */

  /* Success — brand @ 25% */
  --vs-color-tag-success-bg:     rgba(0, 132, 66, 0.25);   /* #008442 @ 25% */
  --vs-color-tag-success-on:     var(--vs-green-300);      /* #85E8A1 */
  --vs-color-tag-success-border: var(--vs-green-400);      /* #4AC76D */
  --vs-color-tag-success-label:  var(--vs-green-300);      /* #85E8A1 */

  /* Error — brand @ 25% */
  --vs-color-tag-error-bg:       rgba(220, 24, 24, 0.25);  /* #DC1818 @ 25% */
  --vs-color-tag-error-on:       var(--vs-red-300);        /* #FF7079 */
  --vs-color-tag-error-border:   var(--vs-red-400);        /* #F93C3A */
  --vs-color-tag-error-label:    var(--vs-red-300);        /* #FF7079 */

  /* Cobalt — brand @ 25% */
  --vs-color-tag-cobalt-bg:      rgba(39, 124, 244, 0.25); /* #277CF4 @ 25% */
  --vs-color-tag-cobalt-on:      var(--vs-cobalt-200);     /* #AFCEFB */
  --vs-color-tag-cobalt-border:  var(--vs-cobalt-400);     /* #277CF4 */
  --vs-color-tag-cobalt-label:   var(--vs-cobalt-200);     /* #AFCEFB */

  /* Inverse (Dark) — white @ 10% */
  --vs-color-tag-inverse-bg:     rgba(255, 255, 255, 0.10);/* white @ 10% */
  --vs-color-tag-inverse-on:     var(--vs-white);          /* #FFFFFF */
  --vs-color-tag-inverse-border: var(--vs-white);          /* #FFFFFF */
  --vs-color-tag-inverse-label:  var(--vs-white);          /* #FFFFFF */

  /* Warning — brand @ 25%. Label #FFE75C = 7.65:1 on #101435 ✓ AA. */
  --vs-color-tag-warning-bg:     rgba(252, 215, 45, 0.25); /* #FCD72D @ 25% */
  --vs-color-tag-warning-on:     var(--vs-yellow-300);     /* #FFE75C */
  --vs-color-tag-warning-border: var(--vs-yellow-400);     /* #FCD72D */
  --vs-color-tag-warning-label:  var(--vs-yellow-300);     /* #FFE75C */

}
```

---

## 2. Usage rules

### 2.1 Binding, minting, and syncing

- **Components bind Tier-2 semantic tokens** (`--vs-color-*`). Bare Tier-1 ramp steps appear in component CSS only where a spec documents it (e.g. the map tooltip's theme-independent `--vs-dark-1`; the `--vs-gradient-highlight` endpoints); anything else is a defect.
- **Forbidden pairings:**
  - `--vs-map-*` (the closed cartographic palette in `map-colors.md`) never appears in UI components, and UI tokens never appear in seating maps.
  - Teal (`--vs-color-accent` / `--vs-color-highlight`, `#13BDC3`) is never text on white — use `--vs-color-accent-dark`.
  - The Blue ramp never substitutes for Info — **Info uses the Cobalt ramp**.
  - Warning is Orange in light and Yellow in dark (D1+D2) — never Yellow in light or Orange in dark.
  - Magenta is never an interactive control/CTA color (rebrand v1.1) — Cobalt owns interaction.
- **How to request a new token:** agents never mint tokens — flag "I need X" to the parent/Vince. Any added binding is documented in this file's Version history.
- **Contact-sheet sync:** new tokens added here must be **manually mirrored into both contact sheets' inline `:root`/`[data-theme="dark"]`** (`vs-web-contact-sheet.html` and `vs-app-contact-sheet.html`) — the bundle sync script `sync-bundles.sh` (source-repo) does NOT do this; unmirrored tokens render as undefined vars.
- **Dark-override gotcha:** a component that binds a fixed ramp value (e.g. a `#474B5E`-family border via a Tier-1 step) does not theme-flip on its own — give it an explicit `[data-theme="dark"]` override or, better, bind the semantic role instead.

### 2.2 Functional color usage guide

**Alerts, banners, and inline messages:**

| State | Background | Text | Border / Icon |
|---|---|---|---|
| Error | `--vs-color-error-container` | `--vs-color-on-error-container` | `--vs-color-error` |
| Success | `--vs-color-success-container` | `--vs-color-on-success-container` | `--vs-color-success` |
| Warning | `--vs-color-warning-container` | `--vs-color-on-warning-container` | `--vs-color-warning` |
| Info | `--vs-color-info-container` | `--vs-color-on-info-container` | `--vs-color-info` |

**Tonal component pattern (chips, badges, tags):**

| Variant | Background | Text |
|---|---|---|
| Primary tonal | `--vs-color-primary-container` | `--vs-color-on-primary-container` |
| Secondary tonal | `--vs-color-secondary-container` | `--vs-color-on-secondary-container` |
| Accent tonal | `--vs-color-accent-container` | `--vs-color-on-accent-container` |
| Trust tonal | `--vs-color-trust-container` | `--vs-color-on-trust-container` |

### 2.3 Dark-theme functional containers — translucent overlay pattern (May 14, 2026)

In **dark theme**, the four functional roles (Error, Success, Warning, Info) use a **translucent overlay at 25% opacity** as the container background, NOT a deep tonal step. The base hex is chosen per-role to read brightly against the dark canvas:

| Role | Container hex @ 25% | Why |
|---|---|---|
| Error | `rgba(220, 24, 24, 0.25)` — red-500 @ 25% | Red-500 is the brand red identity; at 25% it tints the canvas red without overwhelming. |
| Success | `rgba(0, 132, 66, 0.25)` — **green-600 (#008442) @ 25%** | Brand-fill green at 25%, matching the app cards and consistent with the warning/error/info containers (all brand-fill @ 25%). On-success-container text is green-300 (#85E8A1), which reads AA on this tint (same pairing as the success Tag). Corrected June 4 2026. |
| Warning | `rgba(252, 215, 45, 0.25)` — yellow-400 @ 25% | Yellow-400 is the dark-theme warning fill; container is the same hue at 25%. |
| Info | `rgba(39, 124, 244, 0.25)` — cobalt-400 @ 25% | Cobalt-400 is the info fill in both themes; container is the same hue at 25%. |

**On-container text** in each case is the bright tone of the same family (red-300, green-300, yellow-300, cobalt-200) — bright enough to read on the translucent tint.

**Brand containers (Primary, Secondary, Accent, Highlight, Trust) do NOT use this pattern in dark theme.** They keep deep tonal containers (cobalt-600, magenta-600, teal-600, teal-600, indigo-500). The distinction is intentional:

- Brand container → solid tonal surface (a chip, a tag, a selected pill — needs full opacity to read as "filled UI")
- Functional container → translucent overlay (an alert, an inline message — sits ON existing content as an overlay tint)

**Light theme is unchanged.** Light containers stay with their `-100` step (saturated light tint). The translucent-overlay pattern is dark-mode specific.

### 2.4 Surface hierarchy — visual stack

```
Page canvas:     --vs-color-background         (gray-100 #EFEFF6 / dark #101435)
Default surface: --vs-color-surface            (white)
Muted surface:   --vs-color-surface-dim        (gray-50)
Inset surface:   --vs-color-surface-container  (gray-100 — inputs, wells)
```

Dark contexts (the always-dark set — nav, footer, hero):
```
Dark canvas:     --vs-color-surface-dark        (#04092C)
Dark raised:     --vs-color-surface-dark-dim    (#211A58)
Dark elevated:   --vs-color-surface-dark-raised (#312784)
```

### 2.5 Color role map — visual

```
INTERACTIVE LAYER (cobalt)
  Primary CTAs · Focus rings · Links · Selected states · Form controls
  #1C6CDC  ←→  white text on button  ←→  cobalt-100 tonal chip bg

BRAND EXPRESSION LAYER (magenta)
  Logo context · Marketing banners · Promotional highlights · Brand moments
  #CE3197  ←→  white text  ←→  magenta-100 tonal bg

COMPLEMENTARY ACCENT (teal)
  Supporting chips · Decorative pairings · Data viz accent
  #13BDC3  ←→  DARK ink (not white — teal is too light)

BRAND TRUST (indigo)
  Buyer Guarantee seal · Trust badges · Rewards tier
  #5D50CB  ←→  white text
```

### 2.6 Disabled pattern

```css
/* Disabled — contained/filled */
background-color: var(--vs-color-disabled-container);  /* gray-100 */
color:            var(--vs-color-disabled-content);    /* gray-300 */
border:           none;
cursor:           not-allowed;
pointer-events:   none;

/* Disabled — outlined */
background-color: var(--vs-color-disabled-container);
color:            var(--vs-color-disabled-content);
border-color:     var(--vs-color-disabled-border);     /* gray-200 */
cursor:           not-allowed;
pointer-events:   none;
```

### 2.7 Color-independence rule

No meaning may be conveyed by color alone. Every functional color (error, success, warning, info) must be paired with an icon and/or a text label so the design is accessible to users with color vision deficiencies.

### 2.8 WCAG AA compliance notes

All token pairs meet WCAG AA (4.5:1 text, 3:1 UI components) unless called out.

Pairs to watch:

- `--vs-color-on-primary` (white) on `--vs-color-primary` (#1C6CDC): **4.97:1** ✓ AA
- `--vs-color-on-secondary` (white) on `--vs-color-secondary` (#CE3197): **4.66:1** ✓ AA — marginal, don't use for small/light text
- `--vs-color-accent` (#13BDC3) on white: **~2.0:1** ✗ — teal is never used as text on white surfaces. Use `--vs-color-accent-dark` for any teal text.
- `--vs-color-warning` (#FE894E) on white: **~3.1:1** — UI fill and icon use only; for text, use `--vs-color-warning-dark` (#D54700, 6.5:1 ✓ AA).
- `--vs-color-info` (#277CF4) on white: **~4.1:1** — UI fill only; for text, use `--vs-color-info-dark` (#003B90, 12.9:1 ✓ AAA).

Dark-theme contrast is evaluated against the raised surface `--vs-color-surface` (`#101435`) that components sit on, not the `#04092C` page canvas (Vince, June 1 2026).

### 2.9 Supporting ramps (bindings at a glance)

Ramps in the palette that are unbound or only partially bound to semantic roles. They may be used for editorial, data visualization, or extended UI accents:

| Ramp | Range | Notes |
|---|---|---|
| **Orange** | `#FFF5F0` → `#D54700` | **Partially bound:** `orange-400` drives `--vs-color-warning` (light); `orange-600` drives `--vs-color-warning-dark` + `--vs-color-warning-line` (light). Other steps are supporting only (promo/urgency). |
| **Yellow** | `#FFE75C` → `#FCD72D` → `#3D2C00` (v1.3) plus `#FFF9D6` → `#E8A93A` (existing) | **Bound:** drives the `--vs-color-warning` family in `[data-theme="dark"]` (D1, May 13 2026). Other steps available for rewards, ratings, highlights. |
| **Blue** | `#D9F2FC` → `#065474` | Full ramp. No semantic role. **Info uses the Cobalt ramp**, not Blue — do not substitute. |
| **Lime** | `#F3F7DE` → `#2D6D1B` | Full ramp. No semantic role. Available for data visualization, extended accents. |
| **Indigo extras** | `#8477D9` (350 — `--vs-color-trust` on dark), `#4038A6` (450 — dark-mode supporting / dark tooltip), `#9B83F7` (325 — dark Indigo tag outline/label) | Available for trust + data viz expansion. |

### 2.10 Theme switching — implementation pattern

```html
<body data-theme="light">  <!-- or "dark" -->
  …
</body>
```

```javascript
// Toggle theme — supports View Transitions API for circular reveal,
// falls back to cross-fade on browsers without the API.
function toggleTheme(originX, originY) {
  const body = document.body;
  const next = body.dataset.theme === 'dark' ? 'light' : 'dark';

  if (document.startViewTransition) {
    // Circular reveal from origin (modern Chromium)
    document.documentElement.style.setProperty('--reveal-x', originX + 'px');
    document.documentElement.style.setProperty('--reveal-y', originY + 'px');
    document.startViewTransition(() => { body.dataset.theme = next; });
  } else {
    // Cross-fade fallback — enable transitions briefly during swap
    body.classList.add('theme-transitioning');
    body.dataset.theme = next;
    setTimeout(() => body.classList.remove('theme-transitioning'), 400);
  }
}
```

```css
/* Cross-fade fallback — only during the swap, not at rest */
body.theme-transitioning,
body.theme-transitioning * {
  transition:
    background-color 300ms ease,
    color            300ms ease,
    border-color     300ms ease,
    fill             300ms ease,
    box-shadow       300ms ease !important;
}

/* View Transitions circular reveal (Chromium) */
@supports (view-transition-name: root) {
  ::view-transition-old(root),
  ::view-transition-new(root) {
    animation: none;
    mix-blend-mode: normal;
  }
  ::view-transition-new(root) {
    animation: reveal 500ms cubic-bezier(0.4, 0, 0.2, 1);
  }
  @keyframes reveal {
    from { clip-path: circle(0% at var(--reveal-x, 50%) var(--reveal-y, 50%)); }
    to   { clip-path: circle(150% at var(--reveal-x, 50%) var(--reveal-y, 50%)); }
  }
}
```

---

## 3. Anti-drift contract

> **Consume tokens by name only.** Never restate a resolved hex in a component spec except as a parenthetical comment.
>
> **Never invent ramp stops.** §1.3 is the complete inventory — there is no teal-800 (the teal ramp ends at 600); every brand and functional ramp ends at 600 unless this file documents an extra step (`cobalt-450`, `indigo-325`/`350`/`450`, `yellow-700`, `gray-700`, `white-75`/`dark-75`). Check the table; never extrapolate. *(Written without the token prefix on purpose — a nonexistent stop must never enter the token dictionary, not even as a counter-example.)*
>
> **Never mix `--vs-map-*` into UI.** The cartographic palette (`map-colors.md`) is a closed system for seating-map zones only — UI components never bind map tokens, and maps never bind UI tokens.
>
> **Never write side-by-side theming.** One token set; `[data-theme]` on `<body>` resolves light/dark. No per-component theme forks, no duplicated light/dark markup.
>
> **Agents never mint tokens** — flag "I need X" to the parent/Vince; new tokens land here first, then get mirrored into both contact sheets' inline token copies (§2.1).
>
> **You may NOT change** any hex, ramp step, token name, or role binding — palette and binding changes are Vince-gated decisions, never build-time edits.
>
> **Email/marketing use:** these tokens are the base palette when a component serves as a *tailored base* per the package router's email/marketing mode — tailor minimally, stay anchored to the roles above; brand alignment is elevated there, never abandoned.

---

## Version history & decisions

### July 9 2026 — Secondary-button interaction tokens (v1.3 amendment)

Item 2 of the v1.0.1 backlog (direction Vince July 8 2026; model resolved Vince July 9 2026). Component-side story: `web/components-buttons.md` §5/§9 + its Decisions log.

| Area | Change | Reason |
|---|---|---|
| **New:** `--vs-color-primary-container-pressed` | Light `cobalt-200` `#AFCEFB` · dark `cobalt-500` `#0951B6` | Web Secondary button pressed fill (solid container model). Dark value follows this file's dark-ramp convention: cobalt-500 is the interaction stop adjacent to the cobalt-600 dark container (the same stop `primary-dark` binds). |
| **New:** `--vs-color-primary-tint` | `rgba(39, 124, 244, 0.25)` — cobalt-400 @ 25%, theme-independent | Interactive cobalt tint on dark chrome (`.vs-surface-dark` light-theme dark islands) — web Secondary (white-stroke) hover. Matches the established brand-hue @ 25% dark-tint pattern (§2.3). |
| **Re-scoped:** `--vs-color-primary-dark` annotation | "Hover on primary bg" → explicitly the PRIMARY (filled) button's own darker-hover stop | The old wording read as a general button-hover story and contradicted the component spec (Secondary hover = `primary-container`). See Superseded values. |

### v1.3 — App dark mode + ramp additions (May 2026)

This release added dark-mode theming for the React Native app system and the new ramp values that dark mode requires.

| Area | Change | Reason |
|---|---|---|
| **Theming model** | All semantic tokens now have a light value (`:root`) and a dark value (`[data-theme="dark"]`). | Single source of truth for both platforms; web can adopt dark mode later by toggling `data-theme`. |
| **Primary on dark** | `--vs-color-primary` → `cobalt-400` (`#277CF4`) under dark theme | Brighter Cobalt reads better on the `#04092C` dark canvas while keeping the Cobalt identity. |
| **Indigo→Cobalt for app** | App's current Indigo CTA (`#0951B6`) is replaced by Cobalt across both themes. | Web+Mobile unification (v1.1 rebrand), now extended to native. |
| **Yellow ramp** | New 5-step ramp added; no semantic binding at release (resolved as D1 below). | App dark palette includes a yellow family not present in web. |
| **Magenta-light (`magenta-200`)** | New ramp step `#F7B4DF`. | Provides legible "on-secondary-container" text when the dark-mode secondary container is the deep magenta `#440C36`. |
| **Dark-mode error tints** | New `red-300` `#FF7079` and `red-400` `#F93C3A`. | Brighter, lower-saturation red reads as "alert" on a dark canvas; deep red `#DC1818` disappears into noise. |
| **Dark surfaces** | Existing `dark` (#04092C), `indigo-600` (#211A58) reused. New: `--vs-dark-1` (#101435), `--vs-dark-2` (#242947). | Dark mode needs a 4-step elevation tint scale on dark canvas (canvas / raised / inset / elevated). |
| **`surface-variant` re-themed (June 25 2026)** | Dark value `indigo-600` (#211A58, unused) → `dark` (#04092C). Light unchanged (#EFEFF6). | Checkout 2.0 page canvas = neutral-variant `#EFEFF6` (light) / `#04092C` (dark) — a recessed band beneath `surface-bright` cards. Verified zero prior consumers, so the dark re-theme is non-breaking. (Vince directive.) |

The three open questions this release raised (Yellow's semantic role · warning in dark · Indigo's dark-mode interactive role) were resolved May 13 2026 — see the Decisions resolved table below (D1, D2, D3).

**Ramp additions relative to the original imported palette** (the ramp reference in §1.3 is the canonical inventory): v1.1 — `cobalt-450`. v1.3 — `indigo-450`, `yellow-700`, `dark-1`, `dark-2`. June 1 2026 — `indigo-325`. July 1 2026 — `gray-700` added; `gray-600` re-slotted to `#101435`. All `-100`–`-600` steps, all `-200` tints, `indigo-350`, and the white/dark alpha steps predate those additions.

### Decisions resolved (May 2026)

The v1.3 dark-mode pass surfaced six binding questions. All resolved with Vince May 13, 2026.

| # | Question | Resolution |
|---|---|---|
| **D1** | Yellow's semantic role | **Warning, dark theme only.** Yellow ramp drives `--vs-color-warning` family under `[data-theme="dark"]`. |
| **D2** | Warning in dark = Orange or Yellow | **Yellow** takes over (D1). Light theme stays Orange. |
| **D3** | Does Indigo retain an interactive role in app? | **Deliberately open.** Indigo stays trust-only by default; if a component example surfaces a clear need (e.g. visited link, second-tier CTA), bring it back for review before binding. Don't silently add an interactive Indigo token. |
| **D4** | Trust on dark | **Reuse existing `indigo-350` (`#8477D9`).** No new ramp step. Matches an already-documented supporting tint. |
| **D5** | Success on dark | **`green-500` (parity with light).** Stick with whatever component examples use; default to parity. |
| **D6** | Light pink `#F7B4DF` (`magenta-200`) | **`--vs-color-on-secondary-container` in dark.** Light magenta text reads cleanly on deep magenta-600 container. |

**D3 working principle:** Indigo's interactive role in the app is **decided by usage, not by token bookkeeping.** When any future spec needs a color that the current semantic system can't supply, surface it as an option to Vince — don't silently bind Indigo to a new interactive role. Document any added bindings in this Version history.

### Palette-alignment pass — v1.2 (April 2026)

Post-rebrand, the canonical brand palette was reconciled against this token file. Four changes resulted:

| Role | v1.1 → v1.2 | Reason |
|---|---|---|
| **Warning** (`--vs-color-warning`) | Yellow 600 `#E8A93A` → **Orange 400 `#FE894E`** | Palette canonical; higher-energy caution signal aligned to VS brand. Yellow 600 remains in ramp as a supporting accent. |
| **Warning container** | Yellow 100 `#FFF9D6` → **Orange 100 `#FFF5F0`** | Matches new warning main. |
| **Warning dark / on-container** | Yellow 600 `#E8A93A` → **Orange 600 `#D54700`** | 6.5:1 on white ✓ AA. |
| **Info** (`--vs-color-info`) | Cobalt 500 `#0951B6` → **Cobalt 400 `#277CF4`** | Palette canonical. Container still `cobalt-100`, text still `cobalt-600` for readability. |
| **Indigo 350** | — | New ramp step `#8477D9` documented (unbound to a semantic role at the time; bound to dark-mode trust in v1.3/D4). |
| **Orange ramp** | — | Full 100–600 ramp documented; only `orange-400` and `orange-600` are semantically bound (Warning). |
| **Blue ramp** (`#27B2EF` family) | — | Explicitly marked as **supporting only** — no semantic role binding. Info uses the Cobalt ramp, not Blue. |

### Rebrand note — v1.1 (April 2026, still in force)

**Effective April 2026:** The VS primary interactive color changed from Magenta to Cobalt as part of a Web + Mobile design system unification initiative.

| Role | Before | After |
|---|---|---|
| **Primary** (CTAs, controls, focus, links) | Magenta `#CE3197` | Cobalt `#1C6CDC` |
| **Secondary** (brand expression, marketing) | Teal `#13BDC3` | Magenta `#CE3197` |
| **Accent** (trust, guarantee, rewards) | Indigo `#5D50CB` | Teal `#13BDC3` |
| **Brand trust** (guarantee seal) | Indigo `#5D50CB` | Indigo `#5D50CB` (unchanged) |

The logo, brandmark, and Buyer Guarantee seal are unaffected — those are brand identity assets, not interactive UI tokens.

---

## Superseded values (footnote — never build from this section)

| Superseded item | Stale value | Current value | When / why dropped |
|---|---|---|---|
| `--vs-color-primary-dark` annotation (§1.4.1 row + §1.5 comment) | "Hover on primary bg — 7.33:1 on white" — read as the system-wide button-hover story | "Darker-cobalt hover stop for the PRIMARY (filled) button's own primary-filled bg — NOT a general button-hover token; Secondary hover = `primary-container`" | July 9 2026 — Secondary hover fix (v1.0.1 item 2): the token layer and `web/components-buttons.md` now tell one consistent hover story. |
| `--vs-color-on-surface` ramp alias (old semantic reference table) | `gray-600` | `gray-700` (hex unchanged, `#04092C`) | July 1 2026 gray re-slot: `gray-600` moved to `#101435`, new `gray-700` = `#04092C`; the CSS was repointed but the old summary-table row still said `gray-600`. Dropped in the July 6 2026 restructure. |
| "Supporting ramps (no semantic binding)" v1.2-era table — Yellow row | "Full ramp. No semantic role in v1.2. … Previously used for warning in v1.1." | Yellow **is bound**: drives the dark-theme `--vs-color-warning` family (D1, May 13 2026) | The file carried both the v1.2 table and the v1.3-updated table; merged into §2.9 using the current binding, July 6 2026. |
| v1.3 release note: "Yellow ramp … **no semantic binding yet** — open question for Vince", parked "under 'Decisions Needed' at end of file" | unbound / open question | Resolved D1/D2 (May 13 2026); the "Decisions Needed" section never existed | Pointer repointed to the Decisions resolved table, July 6 2026. |

---

*Promotion path: 01 Working → 02 Updated (after Vince review) → 03 Final*
