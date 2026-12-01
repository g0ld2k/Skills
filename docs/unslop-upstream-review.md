# Unslop upstream security and provenance review

The independent static review covered the full Git tree of Damir Sokolovsky's
`unslop` at revision `620163eedb3529d9cd23a3994ed8d287d06f760d`. It verified all
29 regular blob hashes, read 23 text files, and inspected the six WebP images.
The review used source and image inspection only. It did not install the
upstream plugin or dependencies, run its code or tests, or render the HTML
examples. The review applies to the pinned revision and makes no runtime or
exploitability claims. [Upstream tree](https://github.com/heydamir/unslop/tree/620163eedb3529d9cd23a3994ed8d287d06f760d)

- **Live capture**

  The snapshot script removes script elements before serializing the cloned DOM. The serialized HTML can retain event attributes, embeds, and external URLs. It writes HTML and a screenshot locally, where captured page content can persist. The package omits the capture helper and its dependencies. [Snapshot source](https://github.com/heydamir/unslop/blob/620163eedb3529d9cd23a3994ed8d287d06f760d/skills/unslop/scripts/snapshot.mjs#L148-L193)

- **Story rendering**

  The renderer serves files from the selected directory on loopback, with a realpath containment check. Rendering recursively clears the fixed `.story-frames` directory and ffmpeg can overwrite the output video. Playwright resolution can load from the caller's project, the browser may come from `CHROME_PATH` or a system path, and ffmpeg resolves through `PATH`. The package omits the story scripts and the local server, filesystem effects, and executable dependencies they introduce. [Server and frame setup](https://github.com/heydamir/unslop/blob/620163eedb3529d9cd23a3994ed8d287d06f760d/skills/unslop/scripts/story.mjs#L382-L410), [path guard](https://github.com/heydamir/unslop/blob/620163eedb3529d9cd23a3994ed8d287d06f760d/skills/unslop/scripts/story-path.mjs), [dependency resolution](https://github.com/heydamir/unslop/blob/620163eedb3529d9cd23a3994ed8d287d06f760d/skills/unslop/scripts/story.mjs#L16-L37), [encoding and cleanup](https://github.com/heydamir/unslop/blob/620163eedb3529d9cd23a3994ed8d287d06f760d/skills/unslop/scripts/story.mjs#L488-L504)

- **Examples and images**

  All three HTML examples load unpinned Tailwind JavaScript from a CDN and request hosted fonts. The upstream reference list credits Damir for five WebP examples. The review found no separate provenance for the sixth WebP, the blob illustration used by the hero example. The package omits the examples and assets, avoiding those network loads and redistribution of the images. [Dashboard](https://github.com/heydamir/unslop/blob/620163eedb3529d9cd23a3994ed8d287d06f760d/examples/dashboard.html#L7-L9), [hero](https://github.com/heydamir/unslop/blob/620163eedb3529d9cd23a3994ed8d287d06f760d/examples/hero.html), [store](https://github.com/heydamir/unslop/blob/620163eedb3529d9cd23a3994ed8d287d06f760d/examples/store.html#L7-L9), [credited references](https://github.com/heydamir/unslop/blob/620163eedb3529d9cd23a3994ed8d287d06f760d/skills/unslop/references/refs.md)

- **Image services**

  Upstream documents optional provider setup and asks for consent before generation. The reviewed tree contains no configured provider or automatic upload. The package omits provider setup and generation guidance because the audit workflow needs neither a service connection nor a paid generation request. [Visuals guidance](https://github.com/heydamir/unslop/blob/620163eedb3529d9cd23a3994ed8d287d06f760d/skills/unslop/references/visuals.md#L44-L60)

- **Design references and effects**

  The adaptation retains the written redline passes, signs of slop, visual composition, token examples, and right-to-left guidance. Upstream also embeds an animated canvas implementation in its effects reference. The skill keeps the art-direction advice for existing assets, such as using duotone to match a palette, and omits the renderer and animation loop. [Upstream effects](https://github.com/heydamir/unslop/blob/620163eedb3529d9cd23a3994ed8d287d06f760d/skills/unslop/references/effects.md) · [Adapted visuals](../skills/unslop/references/visuals.md)

- **Installation and updates**

  The upstream README offers mutable-branch installs and optional marketplace auto-updates. The package omits the upstream install and update instructions and metadata so the pinned review stays tied to the source used for the adaptation. [Upstream README](https://github.com/heydamir/unslop/blob/620163eedb3529d9cd23a3994ed8d287d06f760d/README.md#L7-L59)

The adaptation ships Markdown and display metadata. Its
[credits and license notice](../skills/unslop/CREDITS.md) stay with the skill
in both bundle and standalone distributions.
