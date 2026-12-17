# Site design language

The rules every page follows. Values live in `_sass/_themes.scss` (colour) and `_sass/_variables.scss` (type, spacing); change them there, never in a page.

## 1. Character

An editorial, published-paper look: warm paper, dark ink, one rust accent, hairline rules instead of boxes. Serif carries the voice (titles, prose), sans carries listings and controls, mono marks indices and data. Below 900 px the site behaves like a phone app: system UI face, top bar, glass dock.

## 2. Type

1. Families: `--font-display` Source Serif 4 (titles, prose); `--font-body` Inter (listings, meta, controls), replaced by the system stack below 900 px; `--font-mono` IBM Plex Mono (eyebrows, badges, tables, figure labels). Chinese falls back to Songti SC (display) and PingFang SC (body). All web fonts are self-hosted.
2. Weights shipped: 400, 500, 600. Body text is 400 everywhere; 300 and 700 are not used.
3. Scale:

| Role | Size | Face / weight | Source |
|---|---|---|---|
| Landing statement | clamp(1.9, 3.6vw, 3.15rem), 1.85rem phone | display 400 | `.hero-title` |
| Page title | clamp(1.95, 3vw, 2.4rem), 34 px phone | display 600 | `.page-title` |
| Long-form h2 | 1.7rem | display 500 | `.prose h2` |
| Section heading | 1.5rem | display 600 | `$section-heading` |
| Contact line | 1.3rem | display 400 | `.home-contact-line` |
| Item title | 1.125rem, line 1.3 | display 600 | `$item-title` |
| Prose | 1.055rem, line 1.72 | display 400 | `.prose` |
| Group heading | 1rem | body 600 | `.proj-group-title` |
| Page description | 0.98rem, 15 px phone | body 400 | `.page-desc` |
| Item text | 0.9375rem, line 1.5 | body 400 | `$item-text`, `$item-leading` |
| Item meta, dates, links | 0.875rem | body 400 / 500 | `$item-meta` |
| Long-form h3 | 0.82rem caps, 0.08em | body 600 | `.prose h3` |
| Figure and media caption | 0.8rem, line 1.55, left | body 400 | `.fig figcaption`, `.caption` |
| Table | 0.9rem rendered (transparent in both themes) | mono | `.prose table` |
| Eyebrow, card label | 0.7rem caps, 0.08 to 0.12em | mono | `.eyebrow`, `.contrib > p` |
| Badge, footer | 0.66rem caps | mono | `.pub-venue`, `.pub-cites`, `.site-footer` |

4. Titles use `text-wrap: balance`; item text uses `pretty`.

## 3. Colour tokens (`_sass/_themes.scss`)

| Token | Light | Dark | Use |
|---|---|---|---|
| `--bg` | #f4f1ea | #131316 | page |
| `--bg-elev`, `--rail-bg` | #faf8f3 | #18181c | sidebar |
| `--surface` | #fffdf9 | #1c1c21 | badges, buttons, figure boxes |
| `--ink` | #17161a | #ebe8e0 | titles, strong |
| `--ink-2` | #45434c | #bfbcb4 | body text |
| `--muted` | #686571 | #8a8791 | meta, captions |
| `--rule` / `--rule-strong` | #ddd8cc / #c6c0b2 | #2a2a31 / #3b3b44 | hairlines / emphasised hairlines and borders |
| `--accent` / `--accent-ink` | #b5461f / #8f3616 | #e8794a / #f09a74 | links, markers, active state / hover |
| `--on-accent` | #ffffff | #131316 | text on an accent fill |
| `--accent-soft`, `--tint`, `--tint-strong` | accent at 10 / 5.5 / 9.5 % | accent at 14 / 8 / 15 % | quiet fills |
| `--row-hover`, `--row-active` | ink at 4.5 / 7.5 % | ink at 6 / 10 % | sidebar rows |
| `--logo-well` | #ffffff | #f4f1ea | logo tiles |
| `--fig-blue` | #2f5d8a | #8fb3dc | second hue, figures only |

One accent. Blue appears only inside figures. Text reaches 4.5:1 against its background in both themes.

## 4. Layout and spacing

1. `$rail-width` 264 px sidebar, `$text-width` 880 px reading column, 192 px index column, `$content-width` 1320 px, `$content-gutter` 3rem; 16 px gutter below `$rail-bp` (900 px).
2. `$space-section` 2.8rem between sections (2.75rem phone), `$space-label` 1.4rem heading to first row, `$space-group` 2rem between groups, `$space-row` 1rem between content and rule.
3. Lists are ruled rows: 1 px `--rule` (0.5 px phone), 300 px 16:9 thumbnail (`$item-thumb`) centred between rules, `$item-thumb-gap` 1.75rem. Offsets: meta to title 0.45rem, title to text 0.35rem, text to links 0.6rem.
4. Figures: 2rem above and below, caption 0.75rem under the image.

## 5. Shape and depth

1. Radius: 4 px media; 5 px badges; 6 px framed figures, cards and code; 7 to 10 px controls, rows, logo tiles and menus; 999 px pills and the dock.
2. Flat by default. `--shadow` belongs to the language popover only. The landing buttons and the glass dock are the two deliberate exceptions.
3. Cards (`.contrib`): 1 px `--rule` border, 3 px accent top edge, number in mono, 2 px lift on hover.

## 6. Links and controls

1. Prose links: accent with a 35 % underline that fills on hover.
2. Link rows in listings: accent or `--ink-2`, weight 500, no underline at rest, 1 px bottom border on hover.
3. Names and affiliations: `--ink-2` with a dashed `--rule-strong` underline, solid accent on hover.
4. Item titles: `--ink`, accent on hover (whole row or tile triggers it).
5. Badges: venue is solid accent; citations are outlined on `--surface`; both 1.45rem high.
6. Focus: one ring for every control, 2 px solid `--accent`, offset 2 px.
7. Landing primary button: #b5461f with white text in both themes, since it always sits on video.

## 7. Motion

1. Colour and border changes 0.14 to 0.18 s ease.
2. Thumbnails scale to 1.02 over 0.5 s `cubic-bezier(0.2, 0.7, 0.2, 1)`.
3. Panels and page transitions use `cubic-bezier(0.32, 0.72, 0, 1)`, 0.22 to 0.38 s.
4. `prefers-reduced-motion` removes page transitions and landing-page motion.

## 8. Images and video

1. Listing media are 16:9, `object-fit: cover`, 4 px radius, muted loops with a same-frame poster.
2. Side-by-side media on project pages share a 16:9 box with `contain` on a faint fill; a lone image keeps its own proportions.
3. The landing loop is scenery only: four clips of equal length, 0.8 s cross-fades, last frame flows into the first.
4. Raster figures get a 1 px `--rule` border and 6 px radius. Diagrams are inline SVG coloured by tokens, so they follow the theme; they scroll sideways below 600 px.
5. All media are served from the site itself.
6. A project film (`film:` in the front matter, `.page-film`) sits between the page head and the cover: 16:9, 6 px radius, poster with one play disc in the landing button's colour, native controls and sound from the first click, `preload="none"`. Links to other platforms go in the caption line.

## 9. Dark mode

`html[data-theme="dark"]` swaps tokens only: near-black neutral page, warm off-white ink, a lighter rust. Photos and video are not dimmed. Logo tiles stay light so dark wordmarks read.

## 10. Phone

44 px top bar, 34 px large title, 0.5 px rules, glass dock with a lit pill on the current page, 44 px targets.
