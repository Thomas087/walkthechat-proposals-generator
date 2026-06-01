---
name: Kinetic Blueprint
canvas:
  aspectRatio: 16/9
  maxWidth: 1600px
  designSize: 1600x900
  padding: 36px 56px
  pageBackground: '#d9dadc'
colors:
  surface: '#f9f9fb'
  surface-dim: '#d9dadc'
  surface-bright: '#f9f9fb'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f3f3f5'
  surface-container: '#eeeef0'
  surface-container-high: '#e8e8ea'
  surface-container-highest: '#e2e2e4'
  on-surface: '#1a1c1d'
  on-surface-variant: '#434656'
  inverse-surface: '#2f3132'
  inverse-on-surface: '#f0f0f2'
  outline: '#747687'
  outline-variant: '#c3c5d8'
  surface-tint: '#064ceb'
  primary: '#003cc1'
  on-primary: '#ffffff'
  primary-container: '#1652f0'
  on-primary-container: '#dadfff'
  inverse-primary: '#b7c4ff'
  primary-fixed: '#dde1ff'
  primary-fixed-dim: '#b7c4ff'
  on-primary-fixed: '#001452'
  on-primary-fixed-variant: '#0038b6'
  secondary: '#5f5e5e'
  on-secondary: '#ffffff'
  secondary-container: '#e5e2e1'
  tertiary: '#9c0006'
  on-tertiary: '#ffffff'
  tertiary-container: '#c8070e'
  error: '#ba1a1a'
  ink-subtle: '#1C1C1E'
  ink: '#0A0A0A'
  warning-yellow: '#FFD60A'
  success-green: '#00C46A'
  border-light: '#E8E8EC'
  text-secondary: '#4A4A4F'
  text-metadata: '#8E8E93'
typography:
  hero-numeral: { font: Geist, size: 140px, weight: 900, leading: 0.85, tracking: -0.045em }
  cover-h1: { font: Geist, size: 88px, weight: 800, leading: 0.95, tracking: -0.045em }
  separator-h2: { font: Geist, size: 76px, weight: 800, leading: 0.95, tracking: -0.04em }
  agenda-h2: { font: Geist, size: 60px, weight: 700, leading: 0.95, tracking: -0.035em }
  content-h2: { font: Geist, size: 50px, weight: 700, leading: 1.1, tracking: -0.03em }
  case-h2: { font: Geist, size: 40px, weight: 700, leading: 1.05, tracking: -0.03em }
  sub-h3: { font: Geist, size: 32px, weight: 700, leading: 1.1 }
  card-h4: { font: Geist, size: 22px, weight: 700, leading: 1.2 }
  body-lg: { font: Geist, size: 28px, weight: 400, leading: 1.3 }
  body: { font: Geist, size: 22px, weight: 400, leading: 1.35 }
  body-card: { font: Geist, size: 18px, weight: 400, leading: 1.4 }
  body-card-sm: { font: Geist, size: 16px, weight: 400, leading: 1.4 }
  label-mono: { font: Geist Mono, size: 13px, weight: 600, leading: 1.2, tracking: 0.05em, transform: uppercase }
  eyebrow-mono: { font: Geist Mono, size: 11px, weight: 600, leading: 1.4, tracking: 0.1em, transform: uppercase }
  hanzi-watermark: { font: Noto Sans SC, weight: 900, leading: 1.0 }
spacing:
  unit: 8px
  gutter-x: 56px
  gutter-y: 40px
  stack-sm: 8px
  stack-md: 16px
  stack-lg: 28px
  section-gap: 48px
---

## Canvas philosophy

The design system is **PowerPoint widescreen, fixed canvas, never responsive**.

- Every slide is locked to **16:9** via `aspect-ratio: 16 / 9`, with `max-width: 1600px`.
- The design size is `1600 × 900` pixels. Type sizes, padding, and layouts are all chosen for this canvas.
- Slides sit centred on a `#d9dadc` page background with a 24px outer margin, so a scrolling browser view shows the deck like a stack of physical pages.
- **Do not use Tailwind responsive prefixes** (`sm:`, `md:`, `lg:`, `xl:`, `2xl:`). They are dead in Chrome `--print-to-pdf` because the print viewport is fixed at ~720px. The HTML view and the PDF would silently diverge. Pick one value per utility.
- **No left menu, no top app bar, no mobile bottom nav.** Slides are documents, not web pages. Navigation belongs to the agenda slide and the section separators.

The slide-base CSS is reproduced in every template `code.html` file in this folder. Copy it into a new proposal; do not invent a different one.

## Backgrounds and rhythm

Slides alternate between four background variants to give the deck visual rhythm:

| Variant | Background | When to use |
|---|---|---|
| Default | `#ffffff` | Standard content slide. |
| `tonal` | `#f3f3f5` | Every 2-3 slides, to break monotony. The "secondary surface". |
| `dark` | `#0A0A0A` | Cover, separators, contact end-slide. Inverts colour pairings. |
| `primary-bg` | `#003cc1` | Every other separator. Use sparingly: one in three separators. |

Inside dark / ink / primary-bg slides the meta strip border colour, accent rule, and slide-number CSS counter all flip to `primary-fixed-dim` (`#b7c4ff`) so contrast is preserved.

## Brand & Style

The aesthetic is **"Refined Brutalist"**. High-contrast, architecturally driven, oriented to a consulting audience that values data-backed rigor and modern efficiency. Personality: **Direct, Sophisticated, Post-Digital**.

**Pillars:**
- **Extreme scale contrast:** 140px hero numerals against 11px Geist Mono labels.
- **Architectural rigor:** 90-degree corners, vertical and horizontal rules, a disciplined 12-column grid inside the slide.
- **Monospaced utility:** All metadata, slide numbers, table headers, eyebrows, and source lines use Geist Mono.

## Colors

Anchored by **Primary Blue** (`#003cc1`), used as the catalyst for structural emphasis: large statistics, table totals, accent rules, pill badges, top-borders on step cards. Balanced by **Ink** (`#0A0A0A`) for dark surfaces and high-contrast headers.

**Usage guidance:**
- **Primary:** Large stat numerals, accent rules, slide-meta `.num` chip, total row in `.data-table`, top-border on process step cards.
- **Ink:** Dark slide backgrounds, ink result-cards inside case studies, headline ink-block for "what the data says" call-outs.
- **Tertiary (`#9c0006`):** Reserved for `pill.red` GAP badges in the problem / solution slide. Punctuation only.
- **Primary-fixed-dim (`#b7c4ff`):** The light-blue accent used on every dark surface. Stat values in ink cards, accent rules and sep-num on dark slides, decorative Hanzi watermarks at 7 to 10% opacity.

## Typography

**Geist** for everything human-readable, **Geist Mono** for technical output.

**Scale (calibrated to a 900px slide height):**

| Element | Size |
|---|---|
| Hero numerals (e.g. `518`, `200+`, `5×`) | 140px |
| Cover h1 | 88px |
| Section separator h2 | 76px |
| Agenda h2 | 60px |
| Content h2 | 50px |
| Case-study h2 | 40px |
| Sub-h3 | 32px |
| Card h4 | 22px |
| Body large (intro paragraph, hero subtitle) | 28px |
| Body | 22px |
| Body in cards | 18px |
| Body small (sub-card copy) | 16px |
| Label mono (table headers, eyebrows) | 12-14px |
| Eyebrow mono | 11px |
| Slide-counter mono (CSS counter, `.slide::after`) | 11px |

Type sizes are set per-element. Do not chain `replace_all` operations on `text-[XXpx]` patterns — sizes cascade.

**Hanzi treatment:** Massive Noto Sans SC characters as decoration only, with `.hanzi-bg` absolutely-positioned, opacity 3% to 10%, sized 480px to 800px depending on slide. Never used as functional content.

## Layout & Spacing

Inside the 1600×900 canvas, a **12-column grid** with `gap-stack-md` (16px).

**Spacing tokens (calibrated to the slide canvas, smaller than full-viewport defaults):**

| Token | Value |
|---|---|
| `unit` | 8px |
| `stack-sm` | 8px |
| `stack-md` | 16px |
| `stack-lg` | 28px |
| `gutter-y` | 40px |
| `gutter-x` | 56px |
| `section-gap` | 48px |

Slide padding: `36px 56px`. Slide-meta strip: `padding-bottom: 14px; margin-bottom: 20px;`.

**Dividers:** Horizontal rules separate content; the slide-meta strip is a 2px ink rule, in-card dividers are 1px border-light, the accent-rule is a 48×3px primary chip.

## Components (and where their patterns live)

Each pattern is shipped as a standalone `code.html` file in `walkthechat_design_system/`:

| Folder | Pattern | When to use |
|---|---|---|
| `01_cover_slide/` | Cover slide | Opening slide. Dark canvas, large title naming what the document IS, 4-column metadata footer. |
| `02_the_opportunity/` | Data stat grid | Market / platform / audit data slide. Hero h2 + 3 or 4 large stat cards + source line. |
| `03_the_problem/` | Problem & solution | Three GAP cards (red pill) each paired with a FIX line. Tonal canvas. |
| `04_our_approach/` | 4-step process + inline case | Social ops, hero workflow, any sequenced process. Top-rule on each step card, optional case-illustration card below. |
| `05_the_plan/` | 5-step funnel + inline case | Influence funnel, KOL flow. Five qualifying-step cards in a single row. |
| `06_the_team/` | Meet our team | Mirrors slide 4 of the WalktheChat × Dior proposal. Eyebrow + "Meet our team." headline, row of three square headshots with ROLE + NAME captions, two-column "Management team" / "Operations team" bio block below. Headshots live at `../images/team/{thomas,jenny,yang_qian}.jpeg`. |
| `07_services/` | Services / quotation | The year-1 fee table with WTC fees on the left and ink pass-through card on the right. Total row in primary blue. |
| `08_case_studies/` | Case study (flagship) | 12-col grid: copy (5/12) + image (3/12) + ink result card (4/12). Used in the dedicated section 7 slides. |
| `09_quotation/` | Cost timeline / forecast | Wide data table for the year-1 cost ramp or quarterly forecast. Decision-gate row in primary-fixed. |
| `10_section_separator/` | Section divider | One per section: dark or primary-bg canvas, giant `sep-num` next to a 76px title. |
| `11_contact_us/` | Contact end-slide | Minimal closing slide, mirrors every handwritten proposal: dark canvas, hanzi watermark, "Contact us." headline, `info@walkthechat.com` at hero-numeral scale, single office-list line. |

**Cards (`.stat-card`):** White (or `#1C1C1E` on dark slides), 1px border-light, 20px padding, 0px radius. Use `border-t-4 !border-t-primary` on process step cards. Use `border-l-4 !border-l-primary` on call-out cards.

**Tables (`.data-table`):** Full-width, 16px font, 11×14 cell padding, 1px bottom border between rows, alternating row stripe at `rgba(0,0,0,0.015)`. Header row: tonal `#f3f3f5` background, primary text, 2px primary bottom border, Geist Mono 12px uppercase. Total row: `!bg-primary !text-white`.

**Pills (`.pill`, `.pill.red`):** 6×12 padding, no radius, Geist Mono 11px uppercase, primary background by default, red for GAP, green for success, yellow for warn.

**Slide meta strip (`.slide-meta`):** Top of every slide except cover, separator, and end. Two columns of Geist Mono 13px uppercase, 2px ink (or primary-fixed-dim on dark slides) bottom border, the `.num` chip on the left in primary blue.

**Slide number (CSS counter):** Auto-incremented via `body { counter-reset: slide-counter }`, `.slide { counter-increment: slide-counter }`, `.slide::after { content: counter(slide-counter, decimal-leading-zero) }`. Bottom-right of every slide, Geist Mono 11px. Skipped on the cover via `.slide:first-of-type::after { content: none }`.

**Case illustration (`.case-illustration`):** Black card with `border-left: 4px solid #b7c4ff`, inline inside service slides. Tag + headline + paragraph + 3 stats. Standard placement: one per service-slide in section 5.

## Elevation & Depth

Philosophically flat. Hierarchy through contrast, scale, and line weight. No shadows, no blurs, no glassmorphism.

- **Tonal layering:** `surface-container-low` (`#f3f3f5`) background blocks separate visual rhythm between white slides.
- **Watermarking:** Oversized Hanzi at z-index 0 with 3% to 10% opacity. Content sits at z-index 2.
- **Strict outlines:** 1px or 2px solid borders define card boundaries.

## Shapes

**Strictly square (0px corners).** Every UI element is sharp. The exceptions previously allowed (2px on progress-bar caps, logo dot) are gone in the slide system — even the `.logo-mark .dot` is a hard square.

## Common mistakes to avoid

| Mistake | Why it hurts | Fix |
|---|---|---|
| `min-height: 100vh` on `.slide` | Lets a slide grow taller than 900px and breaks the 16:9 ratio | Use `aspect-ratio: 16 / 9` and a fixed `max-width: 1600px`. |
| Tailwind `md:` / `lg:` prefixes | Dead in Chrome print-to-pdf (~720px viewport); PDF silently renders mobile fallback | Pick one value per utility. |
| Left sidebar / top app bar / mobile bottom nav | Reads as web app, not document; eats canvas | Remove. Navigation = agenda + separators. |
| Portrait image in a 2-column layout | Image renders 900+ px tall and breaks the slide | Run `file path/to/image.jpeg`. Switch to 3-column 5/3/4 case-study layout with `max-height: 540px`. |
| 12-month timeline on a single slide | The wide table plus forecast overflows 900px | Split into Cost timeline + Performance forecast slides. |
| Chained `replace_all` on `text-[XXpx]` | Sizes cascade through replacements, headlines collapse | Set sizes per-element. |
| Em dashes scattered through body copy | Reads as AI-drafted | Use periods, commas, colons. |
| Insider jargon (`千瓜`, `XHS`, `WFOE`, `KOC`) in body copy | Reads as agency-speak | Plain English. Keep Hanzi only as decoration. |
