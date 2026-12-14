# Responsive web

## Design decisions

- **Working apps and dashboards.** Give useful content the emphasis. For
  example, give a stockout trend the main span of an inventory dashboard,
  with a labeled accent line for the warehouse under review and quieter
  comparison lines.
- **Reflow the hierarchy.** Use the project's CSS tokens to give repeated
  components a consistent rhythm. Let content determine the breakpoint where
  a split wraps or a chart legend moves below its plot. Use logical properties
  and the document's `lang` and `dir` when supporting right-to-left locales.
  Keep visual and source order aligned so focus follows the layout.
  [W3C — Right-to-left text in HTML](https://www.w3.org/International/questions/qa-html-dir.en),
  [WCAG 2.2 — Focus Order](https://www.w3.org/TR/WCAG22/#focus-order)
- **Style the interaction states.** Keep keyboard focus conspicuous when
  removing glows or flattening cards. Use a real button for an action and a
  link for navigation. Keep hover supplemental, and make transitions
  specific to useful feedback. The CSS `prefers-reduced-motion` query can
  suppress nonessential movement while keeping the resulting state clear.
  [WCAG 2.2 — Focus Visible](https://www.w3.org/TR/WCAG22/#focus-visible),
  [W3C technique C39](https://www.w3.org/WAI/WCAG22/Techniques/css/C39)

## Layout and visuals

- On wide responsive web apps and dashboards, keep real app proportions. The shell can fill the viewport with a 240–280px sidebar and fluid content, often capped around 1440–1600px. Let the page run as long as its content. Reserve a narrow centered column for a task that benefits from it, such as reading or a short form.
- A landing hero can show something true with approved existing artwork or the product itself. Use the project's components to show what the page already promises, like one key card or a real result. Use plausible fixture data or approved assets. Use a scene only when the available visual leaves room for copy at the widths and appearances in scope.
- For a web landing hero with suitable existing artwork, compose one scene. The subject sits on one side and the headline sits on a calm part of the same image. A product view can rise from the bottom edge. Place the headline between the navigation and the product view, a little above the true middle.
- Without a scene, try an asymmetric split with the visual given at least half the width, or text over a large product view below it. In a split, center the text block vertically against the visual. Shorten a much taller visual before pushing the text down. Long headlines usually align to the start. Centered text works for one or two short lines.
- On a landing page, keep one primary action and at most one secondary action next to it. Logo, the existing links and one prominent button can keep navigation quiet. If links collapse on narrow screens, give the menu a clear label, visible focus and usable dismissal. Compose the first viewport so it has no dead empty band and the next section is easy to discover. A full-height hero is an option when the content fills it well.
- On narrow web screens, stack a split in reading order, step down headline size and simplify a dense illustration of the product rather than scaling down all its text. Keep essential data and controls available in the real app. Check reflow, zoom, sticky controls and actual text legibility.

## Verify the affected interaction

- **Reflow and zoom.** If content can clip or fall behind fixed UI, test the
  affected viewport and zoom. WCAG 2.2 AA reflow checks vertically scrolling
  content at an equivalent width of 320 CSS px and horizontally scrolling
  content at an equivalent height of 256 CSS px. Check for lost content or
  functionality and unnecessary two-axis scrolling. Parts that need a
  two-dimensional layout, such as a data table, can qualify for an exception.
  When text resizing is in scope, also check 200% enlargement.
  [WCAG 2.2: Reflow](https://www.w3.org/TR/WCAG22/#reflow),
  [Resize Text](https://www.w3.org/TR/WCAG22/#resize-text)
- **Keyboard and overlays.** On forms, menus, and dialogs, take the affected
  path by keyboard. Check focus order, visible focus, and activation. If
  sticky or overlay content covers a focused control, check whether it hides
  the entire control and whether it can be revealed without advancing focus.
  For a modal, check initial focus, tab containment, Escape, and focus on
  dismissal. [WCAG 2.2: Keyboard](https://www.w3.org/TR/WCAG22/#keyboard),
  [Focus Order](https://www.w3.org/TR/WCAG22/#focus-order),
  [Focus Visible](https://www.w3.org/TR/WCAG22/#focus-visible),
  [Focus Not Obscured](https://www.w3.org/TR/WCAG22/#focus-not-obscured-minimum),
  [WAI APG: Modal Dialog](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/)
- **Semantics and recovery.** If a form or custom widget is in scope, inspect
  accessible names, roles, and states, then check labels, errors, and status
  updates along the path. Use the browser accessibility tree or assistive
  technology for semantic claims.
  [WCAG 2.2: Name, Role, Value](https://www.w3.org/TR/WCAG22/#name-role-value),
  [Error Identification](https://www.w3.org/TR/WCAG22/#error-identification),
  [Status Messages](https://www.w3.org/TR/WCAG22/#status-messages)
- **Targets and contrast.** If controls look small, measure the interactive
  bounds and check the 24 × 24 CSS px AA criterion and its exceptions,
  including spacing. If text or control states are difficult to distinguish,
  measure the relevant foreground and background and apply the corresponding
  contrast criterion. [WCAG 2.2: Target Size](https://www.w3.org/TR/WCAG22/#target-size-minimum),
  [Contrast](https://www.w3.org/TR/WCAG22/#contrast-minimum),
  [Non-text Contrast](https://www.w3.org/TR/WCAG22/#non-text-contrast)
