# Signs of slop

Go through every applicable group and note each sign you find with where it
lives. Each line pairs a clue with a possible fix. Check what the treatment
does for the user and whether it belongs to the product before calling it a
defect. Use the project's system and platform conventions first. Pixel values,
CSS and custom hero patterns below apply to responsive web. On native screens,
keep usable system controls, materials, state and density.
[iOS and iPadOS](iOS.md), [macOS](macos.md), [Responsive web](web.md)

## Surfaces and color

- Purple to blue or violet to pink gradients on backgrounds, cards, buttons or the active nav item → one neutral surface, accent only where it means something
- Gradient text in headings, numbers or the logo → solid primary text color
- Colored glows, like `shadow-[0_0_20px_rgba(139,92,246,0.5)]`, `drop-shadow` on emoji or glowing pills → remove, depth from surface steps and hairlines
- Radial color washes or blurred blobs behind content → remove
- Neon borders used as decoration → quiet hairline, often at 6 to 10% opacity in custom web UI. Keep conspicuous focus and required control boundaries.
- Many near identical tints of the same hue for text, like five lavenders → three text roles from one neutral ramp
- Every element highlighted, so nothing stands out → one leading accent in the chrome, with meaningful colors for data and state
- Decorative glass cards with a highlight and colored shadow that interfere with reading → plain raised surface or appropriate native material

## Type

- Heavy headings on every level → use size for hierarchy and reserve the heavier face for the role that needs it. In custom web UI, try 400 to 500.
- Uppercase labels with wide tracking, like `NAVIGATION` or `PAID THIS MONTH` → sentence case at normal or slightly open tracking
- Too many sizes and weights on one screen → a few sizes from the project scale or native text roles
- Numbers in mixed formats, like `$48,210` next to `$124,860.40`, or `07` → one format, tabular figures
- Negative letter spacing on small text → zero or slightly positive
- Repeated italic emphasis that hurts reading → use size, spacing or weight to restore hierarchy

## Icons

- Emoji used as interchangeable nav icons or label decoration, like 🏠 📥 🚀 💰 ⚠️ 📈 🔥 😬 → the project or platform icon set, or drop the redundant cue
- Emoji inside pills and counts, like `18 👤` → plain number
- Icons in arbitrary sizes and colors → consistent sizing and weight within a role, meaningful color for state
- Icons nudged off the column → same icon box width in every row
- A sparkle ✨ for anything AI → remove or use a plain icon only where it explains something

## Spacing

- Arbitrary values, like `mt-[13px]`, `ml-[7px]`, `h-[31px]` → steps on the project scale, or a 4px grid as a web fallback
- Rows with inconsistent padding or gaps → shared rhythm with room for longer text and actual touch targets
- Groups that sit closer to their neighbours than to their own items → smaller gaps inside groups, bigger between them
- Uneven padding inside sibling cards → one padding
- Big empty gaps above a section and cramped space below it → balanced rhythm

## Copy

- Greeting headlines, like `Welcome back, Damir! 👋` → the page or period as the title
- Repeated exclamation marks and `!!` that turn a status into a sales pitch → plain statement
- Changes without a reference, like `+12%!!` or `3 less!!` → `+12% vs last month`, `3 fewer vs last month`
- Wordy placeholders, like `Search anything...` → `Search`
- Hype words, like supercharge, seamless, unlock, magic, revolutionize → what the thing actually does
- Inconsistent trailing periods on short labels and buttons → the project's convention for short strings
- Fake looking data, like `$123,456` or `[X]` → plausible numbers

## Components

- Glowing pills for counts, plans, shortcuts or status → quiet mono text or a keycap
- `PRO`, `New ✨`, `Beta 🚀` badges everywhere → remove or one quiet text badge
- Unrelated custom elements all given the same pill shape → radius by role and size. Keep recognizable system control shapes.
- Charts with rainbow bars or glowing bars that obscure comparisons → muted grid, legible labels and a distinct color or line style for meaningful series
- Every chart or stack in several shades of the accent, so nothing leads → neutral steps with the accent only on the one thing that matters
- Sparklines, tallies or mini bars added as filler → the number, its label and its change. Keep a trend that informs the decision.
- Equal cards side by side with no apparent hierarchy → one main chart, compact stats, varied widths where the questions differ. Keep equal panels for direct comparisons.
- Placeholder marks like a sparkle tile, a glowing dot or a gradient wordmark → consider the product name or an existing simple mark in an authorized redesign. Preserve established brand marks.

## Landing pages and heroes

- A pill badge above the headline, like `✨ Introducing X 2.0` → remove, or a quiet text link if it is real news
- A headline that could fit any product, like `Supercharge your workflow with AI` → say what the product does for whom
- Gradient or shimmer on the headline → solid text
- Floating blobs, orbs, grids and glowing lines behind the hero → plain background or one real product visual
- Everything stacked and centered, headline, text, buttons and a picture below → an asymmetric split or text over a large product view, see the Layout pass
- Three or more buttons, or chips and avatars stacked under the buttons → one primary and at most one secondary action
- `Trusted by 10,000+ teams`, `Loved by 10,000+`, rows of avatar dots or five stars without a source → ask if it is real, then make it quiet and specific or remove it
- Parallax and elements floating on scroll → static layout, motion only with a purpose
- Feature cards with an emoji, a bold title and a vague line each → concrete copy and icons only where useful. Preserve the features themselves.

## Visuals

- Glossy 3D blobs, orbs, liquid chrome shapes or a purple nebula as the hero visual → the product itself or one concrete metaphor for what it does
- Stock robots, glowing brains, circuit lines or holograms for anything AI → remove, or show what the AI actually produces
- Text, fake buttons or a fake logo baked into an image → real text in the page, a clean image without text
- An image that does not blend into the page, with a hard edge and a different black → background matched to the page and a soft mask at the edges
- A decorative visual on every section → give artwork to the places where it helps explain the product

## Motion

- `animate-pulse`, `animate-ping` or breathing glows on things that are not live → static
- `transition-all` and `hover:scale` on cards and buttons → color or surface step on hover, a tiny scale down on press
- Bouncy springs and overshoot in custom web feedback → one consistent ease-out. Preserve useful platform motion.
- Everything flying in on load from different directions → one short fade and rise with a small stagger
- Parallax, floating loops and elements that move on scroll → static layout
- Expensive custom web layout animation that drops frames → targeted transforms or opacity where they preserve behavior

## Right to left

Audit mirroring, layout direction and text direction separately. The platform-specific fixes are in [Right to left](rtl.md). The CSS and HTML clues below apply to web surfaces.

- Arabic or Hebrew text aligned left, or a page without `dir="rtl"` and `lang` → set both on the root and align to the start
- The sidebar, logo and back arrow still on the left of an Arabic screen → mirror the layout with logical properties
- `ml-*`, `mr-*`, `left-*` and `text-left` in an RTL screen → `ms-*`, `me-*`, `start-*` and `text-start`
- Next and back arrows or chevrons pointing the left to right way → mirror directional icons only, keep media controls and objects as they are
- Progress bars filling from the left → fill from the right
- Letter spacing or `tracking-*` on Arabic, often from uppercase label styles → 0
- Fake italic or fake bold on Arabic, or a Latin font falling back to a system Arabic font → a family drawn for Arabic with real weights
- A single face applied without regard for its script coverage or role → pick from the available platform or project families for the character
- Western and Arabic-Indic digits mixed across comparable values, like `٣` next to `3` → locale-aware formatting, preserving identifiers and original content
- Latin words or numbers pushing punctuation to the wrong side, or a sign jumping to the end, like `12%+` → `<bdi>` or `unicode-bidi: isolate`, `<bdi dir="ltr">` for signed numbers
- Tight Latin line height clipping dots and vowel marks → room for the script. For custom web type, try 1.6 to 1.8 for body, 1.3 to 1.4 for headings.
- Latin punctuation in Arabic, like `,` and `?` → `،` and `؟`
- Arabic hype and greetings, like `تجربة ثورية!` or `أهلاً بعودتك! 👋` → what the product does, the page name as the title
- Gradient text, glow or animation on Quranic or other quoted text → plain text in a reading face, exact from a verified source

## Template look

A cleaned-up screen can still feel like a template. Watch for these after the passes.

- Pure grey #161616 page, Inter, white text and the old brand color on one button, on a product whose world is warm or bright → a ramp tinted toward the world and an accent from it
- A headline that would fit another product if you swapped the name → say what this product does, with its own nouns
- A hero visual that is an empty box or a generic picture → a real product view, approved artwork from the world or a layout that works with type and content alone
- Every product getting the same layout, type and palette → let the direction choose

---

Part of unslop by Damir Sokolovsky ([@heydamir](https://x.com/heydamir)), CC BY 4.0. Keep this credit in copies and adaptations.
