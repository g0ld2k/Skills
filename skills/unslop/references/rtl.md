# Right to left

Rules for screens in Arabic, Persian, Urdu, Hebrew or another right-to-left locale. Read this before the passes when right-to-left support is in scope. Script, locale, platform and project requirements take precedence over general pass defaults.

Most RTL problems start with a left-to-right screen with the words swapped, so the text runs one way and everything around it runs the other. Check layout direction and mixed text first, then run the passes as usual.

## Direction

On iPhone, iPad and Mac, use the platform's inherited layout direction,
semantic leading and trailing alignment, and native mirroring. Check the
reading and focus order in the supported locale. Verify that custom controls
mirror with the system and that symbols provided by the system flip only
once. [Apple HIG Right to left](https://developer.apple.com/design/human-interface-guidelines/right-to-left.md)

For web surfaces, use document and component direction.
[W3C Right-to-left text in HTML](https://www.w3.org/International/questions/qa-html-dir.en)

- For a right-to-left page, the root carries `dir="rtl"` and the right `lang`, like `<html lang="ar" dir="rtl">`. Apply the same semantics locally if only a section has different direction or language.
- Use logical properties everywhere, so the layout flips by itself. `margin-inline-start`, `padding-inline-end`, `inset-inline-start`, `text-align: start`, `border-start-start-radius`. In Tailwind that is `ms-*`, `me-*`, `ps-*`, `pe-*`, `start-*`, `end-*`, `text-start` and `rounded-s-*`. A hard `left` or `right`, `ml-*`, `mr-*` or `text-left` is a bug waiting for the other direction.
- Mirror interface structure tied to reading direction. In RTL a leading sidebar moves to the right, a leading logo sits on the right and a back arrow points right. Preserve platform action ordering and the meaning of content with its own direction.
- Check progress bars, sliders and steppers with the platform's RTL conventions. Preserve a data axis, timeline or media scrubber whose orientation has a specific meaning.
- Mirror layout through logical properties. A transform on a whole container would mirror the text inside it.

## Icons

- Mirror icons that show direction or order: back and forward arrows, chevrons in breadcrumbs and next buttons, undo and redo, a list indent, a reply arrow, a send icon, a sidebar toggle.
- Do not mirror icons that show a real object or a universal sign: play, pause and the media controls, a clock, a checkmark, a search glass, a phone, a download arrow pointing down, logos, and anything with Latin letters in it.
- In web UI with root direction, `[dir="rtl"] .icon-directional { transform: scaleX(-1) }` is one approach for the icon alone. For mixed-direction regions, use the icon's effective direction. Use the platform or icon set's mirrored variant when it already provides one.

## Mixed text

In native UI, use the platform's localized string formatting and bidirectional
text support. Test part numbers, account names, currencies and signed figures
inside real sentences and fields. The examples below show the HTML equivalents.

- Latin words, numbers, code, emails and links inside an Arabic sentence go in `<bdi>` or get `unicode-bidi: isolate`, so `Al-Fatiha` or `v2.1` does not drag the punctuation around it to the wrong side.
- Signed numbers and changes, like `+12%` or `-3`, go in `<bdi dir="ltr">`. Otherwise the sign jumps to the far side and reads `12%+`.
- Isolate inline content the user typed, like names and titles, with `<bdi>` so its first strong letter determines its own direction. Keep the table column's alignment stable as the content direction changes.
- Apply LTR direction to fields whose contents must read that way, such as URLs or email addresses. Align the field and label with peer controls and check the caret while editing.

## Numbers

- Format comparable numbers consistently for the locale and product. Western digits (0 to 9), Arabic-Indic digits (٠ to ٩) and Persian digits (۰ to ۹) are distinct choices. Preserve the exact characters in identifiers and source material.
- On web, format with `Intl.NumberFormat("ar-EG")`, `"ar-SA"` or `"ar"` and use an explicit `numberingSystem` if the product requires it. On native platforms use locale-aware formatters.
- Use tabular figures where the face supports them and align comparable figures consistently. For mirrored tables, check which alignment lets users compare values, signs and decimals.

## Type

- Choose a family drawn for the script with well-supported weights. A Latin family from the same design can give mixed lines one texture. Use the system's supported script faces or families already available in the project. This table gives examples.

| Character | Arabic interface family | Latin partner | Optional display |
| --- | --- | --- | --- |
| Precise, technical, calm | IBM Plex Sans Arabic | IBM Plex Sans | IBM Plex Mono for figures |
| Neutral, everyday | Noto Sans Arabic | Noto Sans | Noto Kufi Arabic for large headlines |
| Warm, friendly, modern | Readex Pro | Readex Pro | Reem Kufi for the hero headline only |
| Persian first | Vazirmatn | Vazirmatn | |
| Literary, traditional, religious | Noto Sans Arabic or IBM Plex Sans Arabic for the interface | the matching Latin | Noto Naskh Arabic or Amiri for headlines and reading text |

- Hebrew screens use Noto Sans Hebrew, Heebo or Rubik with the same rules, and Urdu reading text uses Noto Nastaliq Urdu.
- Choose Cairo, Tajawal or other script faces for readability, brand and character.
- Keep the default spacing on joined Arabic script at all sizes. In custom CSS, clear Latin display tracking with `letter-spacing: normal` and check shaping.
- Arabic has no capitals, so there is no uppercase or sentence case to fix. Labels get hierarchy from size, weight and color only.
- Avoid synthesized slant on Arabic. Use weight or color for emphasis when the face has no suitable style.
- Measure legibility for the selected face. For custom web UI, try 15 to 17 CSS px for body and 13 CSS px or larger for captions. On native screens, use scalable text roles and check larger settings.
- Arabic needs room for dots and vowel marks above and below the line. For custom web type, try body line height 1.6 to 1.8 and headings 1.3 to 1.4. Check tight headings and native multiline labels for clipping.
- Do not justify short interface text and do not stretch words with tatweel (ـ) to fill a line. Align to the start.

## Copy

- Arabic punctuation: the comma `،`, the semicolon `؛` and the question mark `؟`. No space before punctuation and one after it. Quotes are `«»` or `""`, chosen once.
- The Copy pass applies. A page name can orient someone more quickly than a greeting like `أهلاً بعودتك يا أحمد! 👋`. Follow the language and project's punctuation conventions.
- Arabic hype words count as hype: ثوري، سحري، مذهل، بلا حدود، الأفضل على الإطلاق، بضغطة زر، مدعوم بالذكاء الاصطناعي. Say what the thing does.
- Copy that reads translated, with English word order, `ال` stuck onto English words, or a different register in every label, gets rewritten in one register. Modern Standard Arabic for most products, a dialect only when the brand really speaks it.
- Short labels: `بحث`, not `ابحث عن أي شيء...`.

## Scripture and quoted text

- Quranic verses, hadith, poetry and other quoted text are copied exactly from a verified source, with their marks, and never rewritten, shortened mid verse or invented. If the screen has placeholder scripture, replace it with real text from a source the user names, or leave the exact slot and say so in the report.
- Use an available face made for reading the text, such as Amiri Quran or a mushaf font for Quranic text.
- No gradient, glow, outline or animation on scripture. It carries the screen through the type, the space around it and the paper it sits on.
- Preserve the source or publisher's verse markers, such as ۝ (U+06DD) and its number, with legible treatment.

---

Part of unslop by Damir Sokolovsky ([@heydamir](https://x.com/heydamir)), CC BY 4.0. Keep this credit in copies and adaptations.
