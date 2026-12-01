# iOS and iPadOS

- **iPhone layout.** If controls sit near system chrome, check whether they
  stay usable within the safe area in a supported compact layout. For text
  entry, show and hide the onscreen keyboard and check the active field,
  errors, and essential actions. Include supported orientations relevant to
  the issue. [Apple HIG: Layout](https://developer.apple.com/design/human-interface-guidelines/layout),
  [Designing for iOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-ios)
- **iPad windows.** If the app adapts across window widths, resize from a
  regular width to a supported narrow width and back with a detail view or
  editor active. Check that navigation and essential actions remain reachable.
  Verify relevant selection and draft retention, and exercise Save and Cancel
  when they are at risk. Include hardware keyboard or pointer input when the
  flow depends on it. [Apple HIG: Layout](https://developer.apple.com/design/human-interface-guidelines/layout),
  [Designing for iPadOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-ipados)
- **Larger text.** If the layout depends on text fitting, try an accessibility
  Dynamic Type size. Check that key labels stay legible and users can still
  identify and reach the action. [Apple: Larger Text evaluation criteria](https://developer.apple.com/help/app-store-connect/manage-app-accessibility/larger-text-evaluation-criteria)
- **Touch and assistive input.** If controls are crowded, inspect actual hit
  regions and spacing. Apple lists 44 × 44 pt as the default control size and
  28 × 28 pt as its recommended minimum for iOS and iPadOS. For
  gesture-dependent actions, check for an alternative. For custom controls,
  check VoiceOver labels, state, traversal, and activation.
  [Apple HIG: Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility),
  [VoiceOver](https://developer.apple.com/design/human-interface-guidelines/voiceover)
