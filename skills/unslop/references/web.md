# Responsive web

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
