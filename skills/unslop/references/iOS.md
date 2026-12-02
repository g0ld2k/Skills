# iOS and iPadOS

## Design decisions

- **Give the content the space and color.** Let the task's focal content, such
  as a route, photo, or chart, carry the strongest color and detail. Keep
  navigation and controls on their native surfaces, with a tint reserved for
  deliberate emphasis. Keep system materials where the app uses them and
  remove custom glass or gradient layers that compete with the content. Use
  semantic system colors for labels, backgrounds, and dividers. Check changed
  colors in light, dark, and increased contrast appearances.
  [Apple HIG — Designing for iOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-ios.md),
  [Layout](https://developer.apple.com/design/human-interface-guidelines/layout.md),
  [Color](https://developer.apple.com/design/human-interface-guidelines/color.md)
- **Group content in points and let it grow.** Take the leading edge from the
  native margins and reuse gaps for repeated groups of labels, values, and
  actions. Use Dynamic Type text styles, or scale a brand font relative to a
  text style. Align related values in columns where they fit. Let rows grow and
  stack inline metadata below its label at larger sizes. Use existing platform
  symbols for familiar actions and give unfamiliar actions a short verb label.
  [Apple HIG — Layout](https://developer.apple.com/design/human-interface-guidelines/layout.md),
  [Typography](https://developer.apple.com/design/human-interface-guidelines/typography.md),
  [SF Symbols](https://developer.apple.com/design/human-interface-guidelines/sf-symbols.md)
- **Compose for available width.** On compact widths, use a single reading
  column for text-heavy content and keep essential controls within safe areas.
  On iPad, use extra width for the work itself. Where the task already has a
  list and a detail, show them together when they fit and present a single
  pane with a clear way back to the list when the window narrows. Use native
  transitions for navigation and reserve custom motion for feedback that
  clarifies a change. Check that the changed state still reads with Reduce
  Motion on.
  [Apple HIG — Layout](https://developer.apple.com/design/human-interface-guidelines/layout.md),
  [Designing for iPadOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-ipados.md),
  [Split views](https://developer.apple.com/design/human-interface-guidelines/split-views.md),
  [Motion](https://developer.apple.com/design/human-interface-guidelines/motion.md)

## Worked example — a recorded hike

A hiking log helps walkers revisit a recorded route and annotate it. A printed
trail guide suggests precise labels, quiet neutrals, and a clear route trace.

- **Before.** On the already selected River Loop detail, a gradient banner
  with “Adventure recap! 🥾” and three tinted stat cards dominate the screen.
  The recorded route sits in a shallow map strip. Editing notes is possible
  through the existing action.
- **After.** Use “River Loop” as the title and give the route map enough space
  to read its shape. Put the strongest color on the actual route trace. A
  distinct outlined start marker is the signature wherever a recorded route
  appears. Set distance, time, and elevation as labeled values in one compact
  group that stacks at larger text sizes. Use “Edit notes” for the existing
  action. Show the detail in a single scroll on iPhone. Give the existing hike
  list and map detail separate panes on a wide iPad, then show the selected hike
  in the same single-column arrangement at narrow widths.
- **Check.** Match the same recorded hike before and after at compact and
  regular widths. Confirm that the route and starting point read clearly, the
  stats and Edit notes remain reachable at an accessibility text size, and the
  same hike and unsaved note survive a resize with the editor open.

## Verify the affected interaction

- **Safe areas and text entry.** On relevant iPhone sizes and supported
  orientations, check that system chrome leaves essential controls usable.
  For text entry, show and hide the onscreen keyboard and check the active
  field, validation errors, and essential actions. At an accessibility
  Dynamic Type size, check that key labels wrap and users can still identify
  and reach the action.
  [Apple HIG — Layout](https://developer.apple.com/design/human-interface-guidelines/layout.md),
  [Typography](https://developer.apple.com/design/human-interface-guidelines/typography.md)
- **iPad resizing.** Resize from a regular width to a supported narrow width
  and back with the affected detail or editor active. Check navigation,
  selection, and draft retention. Exercise Save and Cancel if they are at
  risk. Include attached keyboard and pointer input when the flow uses them.
  [Apple HIG — Designing for iPadOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-ipados.md)
- **Touch and VoiceOver.** Measure the interactive region and spacing around
  crowded controls. Apple lists 44 × 44 pt as the default control size and
  28 × 28 pt as the recommended minimum for iOS and iPadOS. Give essential
  gesture actions an onscreen equivalent. For changed custom controls or
  meaningful visuals, verify VoiceOver labels, state, traversal, and access to
  equivalent information and actions.
  [Apple HIG — Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility.md),
  [VoiceOver](https://developer.apple.com/design/human-interface-guidelines/voiceover.md)
