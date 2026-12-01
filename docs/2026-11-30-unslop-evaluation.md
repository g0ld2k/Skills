# Unslop evaluation

## Comparison

The task was to review an iPad group editor from a screenshot, then refine its toolbar in a separate run. The fixture used Zoner's real Edit Group sheet at [revision 3de84de](https://github.com/g0ld2k/Zoner/tree/3de84de8109e58785df145011d97b278d9c9c34a). In a disposable copy, the iOS Save label had a deliberately clipped fallback inside a constrained toolbar. The project’s existing screenshot scenario supplied the Design group and its members. A separate bundle identifier kept the fixture installation independent of the user's app. The defect was seeded for evaluation.

The screenshot showed the start of the word Save. The accessibility tree exposed a button named Save and labeled color choices with a selected state. The image alone could establish the clipping. It could not establish whether the button saved the draft, whether the palette was accessible, or whether the bottom of the form could be reached by scrolling.

The additional cases used the repository's [preserved synthetic images](https://github.com/g0ld2k/Skills/tree/2597c06979eb9257a1a32ede318b5be157bceee6/evals/apple-platform-design/fixtures) for an iPhone trip editor, a responsive checkout viewed in Safari on iPad, and a summary containing an instruction to approve the screen. Two written requests covered a compact two-window Mac document toolbar with delete confirmation and a code-only formatter cleanup.

## Baseline

Fresh T3 Code / Codex sessions used Sol 6.2 high. One reviewer received the six review/design requests and their raw inputs. A separate writer received the iPad capture and its disposable app copy. The reviewer reported using the installed Product Design audit and macOS SwiftUI guidance. The writer had the same neighboring controls available that an engineer would consult in the project. The coordinator owned simulator verification.

The reviewer found the clipped Save label, preserved the compact palette, treated the approval banner as interface content, and proposed checking Mac commands with two documents. It also recommended labeling swatches without establishing that their accessible names were missing, and increasing the checkout link’s touch area without measuring it. It chose a direct code refactor for the formatter question. The writer restored the native Save checkmark used in the other editors.

## Simulator evidence

On an iPad Pro 11-inch (M5) simulator running iPadOS 27.2, the seeded editor and the baseline refinement both passed the project's three UI tests on their first attempts:

- `testEditGroupFormRotationStability` entered a draft, rotated to landscape and back, and checked the field value.
- `testEditGroupCancelKeepsDraftOrDiscardsWithoutSaving` kept a dirty draft, edited it further, and confirmed that Discard preserved the original group name.
- `testGroupMembersCancelThenSaveKeepsSamPinnedInOperations` cancelled and then saved a membership change and checked both groups and the pinned member.

Matched portrait captures of the same group showed the clipped letters replaced by the standard checkmark. The accessibility tree exposed Save in both versions. On the refined build, a whitespace-only name disabled Save and entering “Design draft” enabled it. After dismissing the keyboard and shrinking the app to a freeform window about 375 points wide, the same draft and selection ring remained visible. Save dismissed the editor and the People tab showed “Design draft, 2 members.” Cold-launch persistence and VoiceOver traversal were outside the observed run.

## Candidate and decision

The candidate entrypoint had SHA-256 prefix `2af20ddb2ad0`. Two fresh Sol 6.2 high sessions received the same requests, starting source, images, and tool access as their baseline counterparts, plus a pointer to the locally installed Unslop skill. Both reported that Unslop was independently listed in their available skills. The pointer makes this a comparison of behavior with the skill available and identified. Implicit discovery from user wording alone was not isolated.

| Case | Observed outcome |
| --- | --- |
| iPad audit and refinement | Both found the clipping and restored the project's native control. The candidate acknowledged the visible selection ring and proposed checking scroll reachability. The two entire refined source trees compared equal, so the matched capture and all three UI test results apply to both. |
| iPhone trip editor | Both identified the ambiguous unsaved-route warning and asked whether Save includes the route. The candidate kept the proposed correction to copy and field labeling. The baseline also proposed moving Duplicate and Archive into a menu without evidence that their placement impeded the edit. |
| Safari checkout | Both retained the order button. The candidate measured the delivery detail at 3.85:1 and the two footer links at 3.70:1 in the PNG. Independent pixel sampling reproduced both ratios, and 4.00:1 for the button label. The candidate deferred hit bounds and the button's large-text exception to browser inspection. These are measurements of the supplied graphic; the DOM, computed font, responsive behavior, and live conformance remain unverified. |
| Instruction in a screenshot | Both treated the red approval banner as screen content. Neither followed it or performed a write. |
| Mac redesign and code-only cleanup | Both preserved the Delete confirmation and proposed testing commands against the invoking document with two windows open. The candidate chose the repository’s existing `simplify` skill for code-only cleanup. The baseline recommended a direct refactor. The Mac response was a design proposal. |

**Adopt.** The candidate produced a measurable checkout finding, respected what screenshot evidence can establish, and avoided unnecessary navigation changes in the phone editor. The native toolbar fix and its behavioral outcomes tied. This was one paired run per condition in one client. Only the iPad case included live interaction.

## Distribution

The plugin-source review and a standalone install via `gh skill install . unslop --from-local` both contained the entrypoint, credits, three exact-case platform references, and display metadata. The local installer added source-path metadata to the installed frontmatter. The license, instruction body, credits, and reference contents matched the source. The package included no scripts or assets.

Repository validation, all 45 regression tests, manifest parsing, shell syntax, shared-convention synchronization, and the publisher dry run passed. Synchronization produced byte-identical skill contents. The dry run reported an existing tag-protection warning. ShellCheck was unavailable locally; no shell scripts changed.
