# Tokens

Starting values for custom responsive web work when the project lacks a suitable system. When the project already has a good system, keep its values and fix how they are used. Let the product's direction move these values. Dimensions below are CSS pixels unless stated otherwise. Use native system roles, dimensions and controls for native work. [iOS and iPadOS](iOS.md), [macOS](macos.md)

## Spacing scale

4, 8, 12, 16, 20, 24, 32, 40, 48, 64, 80, 96, 128

- Inside a control: 4 to 12
- Between related items, like rows in a list: 2 to 8
- Between groups, like a label and its list or two cards: 12 to 24
- Between sections: 32 to 64, landing sections 80 to 128
- Row heights for custom web lists: 32 compact, 36 default, 40 to 44 for touch layouts. Check interactive bounds independently and allow rows to grow with wrapping and zoom. [Responsive web](web.md)
- Hero: 96 to 128 from the navigation to the headline on desktop, 48 to 64 on mobile

## App layout

- Wide viewport: sidebar 240 to 280 wide, content fluid with page padding 24 to 32, capped around 1440 to 1600. In narrow views, collapse or reflow the sidebar without losing navigation or access to the current task.
- Top bar or page header 56 to 64 tall.
- Navigation rows 32 to 36, gap 2 to 4, section labels 24 above and 8 below.
- Comparable stat cards in a row share one height, usually 3 or 4 compact cards per row on desktop. Use fewer columns where labels or figures need room.
- A main chart can span two thirds of the content and be 280 to 360 tall. A narrower list or table next to it can explain the chart. Give two charts equal space when users need to compare them directly.

## Neutral ramps

For custom web apps and dashboards, start with graphite or a ramp just as grey when the product's palette leaves the choice open. For landing pages pick the ramp whose tint matches the world in the direction. Warm suits paper, wood, food, craft and anything human. Ink suits night, sky, water and anything technical. You can tint your own ramp the same way, keeping saturation very low, so a surface never reads as a color on its own.

### Dark

| Role | Graphite | Warm | Ink |
| --- | --- | --- | --- |
| Deepest surface, like a sidebar | #0f0f10 | #12110f | #07080d |
| Page background | #141415 | #161513 | #0b0d14 |
| Card | #19191b | #1c1a18 | #11141c |
| Raised, like an active row or input | #232325 | #262421 | #1a1e28 |
| Hairline | primary text at 8% | primary text at 8% | primary text at 8% |
| Primary text | #ededed | #efe9de | #eef0f5 |
| Secondary text | #a1a1a6 | #aaa398 | #a3a9b8 |
| Muted text and icons | #85858b | #8a847a | #7a8296 |

### Light

| Role | Graphite | Warm | Ink |
| --- | --- | --- | --- |
| Page background | #fafafa | #f7f4ee | #f5f7fa |
| Card | #ffffff | #fdfbf7 | #ffffff |
| Raised, like an active row or input | #f4f4f5 | #efe9df | #eceff4 |
| Hairline | primary text at 8% | primary text at 8% | primary text at 8% |
| Primary text | #171717 | #1f1b16 | #111827 |
| Secondary text | #525252 | #5e554a | #4b5565 |
| Muted text and icons | #737373 | #7b7266 | #6b7487 |

Muted text suits meta and captions. Check at least 4.5:1 for ordinary web text on its actual surface and adjust these values as needed, especially on raised surfaces. Body text uses primary or secondary. Hairlines in these ramps are decorative. Verify any boundary or state indicator needed to identify a control separately.

Starting semantic swatches include positive #4cc38a on dark and #16a34a on light, and negative #e5484d on dark and #dc2626 on light. Verify foreground contrast before using them for text. Pair meaning with a label, icon or another visible cue.

## Accent

- Keep real brand colors. Choose a solid accent when a decorative glow gradient interferes with the role.
- Without a brand color, take it from the world. Warm worlds suit amber, coral or ember orange. Cool worlds suit cobalt, teal or a clear sky blue. Natural worlds suit moss or sage. Avoid the purple to blue family unless the brand really is purple.
- Text on the accent reaches 4.5 to 1 contrast. Darken the accent or use dark text when it does not.
- Give the accent a small area, such as the primary action, the selection and one key figure.

## Buttons

- Hero buttons 44 to 48 tall, desktop navigation buttons 32 to 36, padding 16 to 20 on the sides. Verify the actual interactive bounds for the available inputs.
- Primary on dark: an off white from the ramp with dark text, or the accent. Primary on light: the primary text color as a fill with white text, or the accent.
- Secondary: the raised surface with a hairline, primary text.
- A soft top highlight like `inset 0 1px 0 rgba(255,255,255,0.12)` on dark buttons gives depth without a glow.

## Type families

Pick by the character in the direction. The table illustrates pairings using families already available to the project. Use a system fallback when needed.

| Character | Interface family | Optional partner |
| --- | --- | --- |
| Precise, technical, calm | Geist, Inter, IBM Plex Sans | Geist Mono, IBM Plex Mono, JetBrains Mono for figures and meta |
| Warm, friendly, human | Instrument Sans, DM Sans, Figtree | Instrument Serif or Newsreader for the hero headline only |
| Editorial, literary, crafted | Inter or Instrument Sans for the interface | Newsreader, Instrument Serif or Fraunces for headlines |
| Playful, bold | Space Grotesk, Bricolage Grotesque | a mono for small labels |

Reserve a display face for large headlines. Use the interface family for labels and buttons.

For Arabic, Persian, Urdu and Hebrew, the families and sizes are in [rtl.md](rtl.md). The letter spacing values below are for Latin only.

## Type scale

| Use | Size | Line height | Weight |
| --- | --- | --- | --- |
| Small labels, meta, counts | 12 | 16 | 400, mono welcome |
| Secondary text, captions | 13 to 14 | 20 | 400 |
| Body, nav items | 14 to 15 | 20 to 22 | 400 to 500 |
| Logo wordmark | 16 to 18 | 1 | 500 to 600 |
| Hero subhead | 18 to 20 | 28 to 30 | 400, secondary color, at most 36rem wide |
| Card figures | 28 to 32 | 1 | 500, tabular |
| Page title | 28 to 36 | 1.15 | 400 to 500 |
| Hero headline | 56 to 72 desktop, 36 to 44 mobile | 1.02 to 1.08 | 400 to 500 |

Start at the face's default spacing under 16px. Slightly positive tracking like 0.01em can help small Latin text. Display text from 40px can go to -0.02em and from 56px to -0.03em where the face stays legible.

## Radius

| Element | Radius |
| --- | --- |
| Keycap, tag, small button | 4 to 6 |
| Row, input, button | 8 to 10 |
| Card | 12 to 16 |
| Panel or window | 14 to 20 |

For custom nested shapes, subtract the padding from the outer radius. A 16px card with 8px padding holds items with an 8px radius.

## Icons

For an available web line icon set, try 16 or 18px, a 1.5 stroke where the set supports it, the muted or secondary text color, and an 8 to 10px gap to the label. Adjust by role and keep a usable target for icon buttons.

## Depth

- Dark: surface steps plus a hairline. An active row can carry `inset 0 1px 0 rgba(255,255,255,0.12)` as a top highlight.
- Light: `0 1px 2px rgba(0,0,0,0.05)` for small things, `0 8px 24px rgba(0,0,0,0.06)` for floating ones.

## Motion

For custom web transitions, try one easing curve such as `cubic-bezier(0.22, 1, 0.36, 1)`. Respect reduced-motion preferences.

| Use | Duration |
| --- | --- |
| Hover, press, toggles | 120 to 180ms |
| Menus, popovers, tooltips | 160 to 220ms |
| Entrances, sheets, layout changes | 300 to 500ms |
| Stagger between items | 40 to 60ms, at most six items |

- Rise distance on enter: 6 to 12px. Press scale: 0.97 to 0.98.
- Name transition properties such as color, background, border, opacity and transform. Verify costly or layout-changing motion on the relevant devices.

---

Part of unslop by Damir Sokolovsky ([@heydamir](https://x.com/heydamir)), CC BY 4.0. Keep this credit in copies and adaptations.
