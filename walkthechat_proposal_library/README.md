# WalktheChat Proposal Library

A library of reusable building blocks extracted from three handwritten WalktheChat China-marketing proposals (Emanuele Bicocchi, Karen Walker, Tom Wood). Use this folder to assemble new client proposals from known-good copy instead of starting from a previous client's `.pptx`.

## What's in here

| Folder | Purpose |
|---|---|
| `structure/` | The canonical proposal outline, agenda, methodology table, and pricing/quotation patterns |
| `services/` | One file per WalktheChat service offering (social ops, seeding, KOL campaigns, ads, RED Store, AIGC, strategy) |
| `reusable_blocks/` | Slide-level content blocks that appear verbatim across proposals (market overview, RED stats, editorial mix, etc.) |
| `case_studies/` | One file per brand we can showcase, with context · services · results |
| `images/` | All meaningful images extracted from the source decks, organized as `by-slide/p{1,2,3}/s{NN}/` with a master `INDEX.md` and `INDEX.json` |

## How to assemble a new proposal

1. Open `structure/proposal-template.md` — it lists the 8 standard sections and which files to drop into each.
2. Pick the client-specific bits to write fresh:
   - **Cover** — client name, date
   - **Brand China Audit** — instantiate `reusable_blocks/brand-china-audit-pattern.md` with this client's Red mention count, top FAQ from Chinese consumers, and current Red/WeChat account status
   - **Quotation** — pick services from `services/` and fill in the pricing-quotation template with the agreed scope and currency
3. Decide whether to include the optional **RED Store** section (only if the engagement covers e-commerce).
4. Pick **6–8 case studies** from `case_studies/` (11 available) that match the client's vertical (fashion, jewelry, accessories, F&B, homeware…).
5. Everything else (Company Intro, Market Overview, RED Overview, Social Operation tracks, Influence tracks, Advertising, Methodology, Contact) is reusable verbatim from `reusable_blocks/` and `services/`.

## File format

Every file uses YAML frontmatter for downstream grep/filtering:

```yaml
---
type: service | case-study | block | structure
title: <short name>
tags: [red, wechat, kol, seeding, ecommerce, aigc, ...]
source_slides: [P1-S40, P2-S40, P3-S44]
---
```

`source_slides` traces each block back to the original PPT — `P1` = Emanuele Bicocchi, `P2` = Karen Walker, `P3` = Tom Wood. Slide numbers refer to the slide order inside that deck.

## Images

Each services/reusable_blocks/case_studies file has an `## Images` section listing the extracted visuals from its source slides, with relative paths into `images/by-slide/`. Open `images/INDEX.md` for the full slide → image map across all three proposals.

Filter applied: skipped images < 5KB (decorative icons) and `.wdp`/`.svg`/`.emf`/`.wmf` formats — 424 substantive images kept across the three decks (~43 MB).

## Source decks

The handwritten originals live in `../handwritten_proposals/`:

- `0209_Emanuele_Bicocchi_ChinaMarketingProposal_v6.pptx` — 58 slides, jewelry/accessories, EUR pricing
- `Final_Karen Walker_ChinaMarketingProposal.pptx` — 62 slides, fashion/accessories, USD pricing
- `Final_WalktheChat_TomWoodProject_ChinaMarketingProposal_v10.pptx` — 62 slides, jewelry, EUR pricing, includes RED Store track (most complete template)

The three proposals share ~90% of their copy. Tom Wood is the most complete template (only one with RED Store) and was the primary source for canonical text. Per-client variations are captured in each file's "Variations seen" section.
