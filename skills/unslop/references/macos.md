# macOS

## Design decisions

- **Compose around the work.** Give the most space and visual detail to the
  active document, preview, or data. In an audio editor, the recording's
  waveform can carry the color, with an accent on the selected range and
  restrained transport controls. Draw character from the actual work and use
  system materials and semantic colors in the surrounding window.
  [Apple HIG — Designing for macOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-macos.md),
  [Color](https://developer.apple.com/design/human-interface-guidelines/color.md)
- **Keep useful density.** Align column headers, row values, and inspector
  labels on a shared grid. Keep closely related controls together and use
  larger gaps between groups. Use a native table for data people compare down
  columns and a split view when selection and detail need to stay visible
  together. Keep the selected row legible as keyboard focus moves.
  [Apple HIG — Layout](https://developer.apple.com/design/human-interface-guidelines/layout.md),
  [Lists and tables](https://developer.apple.com/design/human-interface-guidelines/lists-and-tables.md),
  [Split views](https://developer.apple.com/design/human-interface-guidelines/split-views.md)
- **Let the toolbar support the document.** Group related commands, use
  familiar symbols or short action labels, and give frequent commands priority
  at narrow widths. Leave room for the system overflow and keep menu bar
  commands and shortcuts available where the app already provides them.
  [Apple HIG — Toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars.md),
  [The menu bar](https://developer.apple.com/design/human-interface-guidelines/the-menu-bar.md)

## Verify the affected interaction

- **Window and selection.** If the layout is resizable, compare a typical
  window with the narrowest supported size. Open or close any sidebar or
  inspector involved in the task. Check for clipping and confirm that the
  active document or selection still drives the displayed content.
  [Apple HIG — Windows](https://developer.apple.com/design/human-interface-guidelines/windows.md)
- **Commands.** If a command becomes hard to find as the window shrinks or
  focus moves, check its toolbar, overflow, and menu bar entry points where
  applicable. Test existing shortcuts with the relevant window and selection
  active. Check that the command enables and acts on the intended item.
  [Apple HIG — The menu bar](https://developer.apple.com/design/human-interface-guidelines/the-menu-bar.md),
  [Keyboards](https://developer.apple.com/design/human-interface-guidelines/keyboards.md)
- **Keyboard and VoiceOver.** If the interface contains custom controls, a
  sheet, or a dense editor, traverse the affected path by keyboard and use Full
  Keyboard Access where relevant. Check visible focus, order, and activation.
  With VoiceOver, verify the names and state of the affected controls.
  [Apple HIG — Keyboards](https://developer.apple.com/design/human-interface-guidelines/keyboards.md),
  [Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility.md),
  [VoiceOver](https://developer.apple.com/design/human-interface-guidelines/voiceover.md)
- **Confirmation.** When editing an alert or destructive action, exercise
  confirmation and cancellation with disposable data. Check the wording
  against the actual consequence. Verify the default action and dismissal
  behavior against the baseline or the authorized change.
  [Apple HIG — Alerts](https://developer.apple.com/design/human-interface-guidelines/alerts.md)
