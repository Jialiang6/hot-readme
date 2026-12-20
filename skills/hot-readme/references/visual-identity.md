# Visual identity: make the first screen recognisable

A cover is the whole first screen, not only a banner image. It is whatever a visitor
sees before scrolling: the mark or screenshot, the project name, the promise, the
primary action, and maybe one badge. A useful cover helps a reader recognise the
project and find the first step. It does not pretend the project has evidence it lacks.

Use this reference when the README opens with only a heading and paragraphs, when the
user asks for a logo, banner, cover, or more attractive first screen, or when reviewing
a page that is correct but visually generic. Not every README needs new artwork. If a
real logo, screenshot, or brand guide already exists, reuse it and build around it.
Replace existing brand assets only when the user asks.

## Start from the project, not from a template

Before drawing anything, write a short private design brief:

- **Subject:** one concrete noun or action from the product. A log tool may use a
  filtered stream; a README skill may use a page; a chat client may use a window. Do not
  default to a rocket, robot, sparkle, or generic AI orb.
- **Mark:** one simple idea that still reads at 48–128 px. Prefer geometric shapes,
  strong silhouette, and two or three colors. Do not try to illustrate every feature.
- **Palette:** three tokens derived from the product or existing brand: ink, background
  or tile, and one accent. Avoid stock gradients, glass panels, and neon purple unless
  the repository already uses them.
- **Promise:** one short line, under 20 words. Name the outcome or the pain removed. Do
  not use adjectives that need evidence ("fastest", "best", "revolutionary").
- **Primary action:** the one install, download, or run destination the reader should
  reach first.
- **Proof:** a real screenshot, GIF, transcript, or evaluation if one exists. If none
  exists, plan a clearly labelled explanatory diagram or a TODO for a real asset.
- **Asset location:** follow the repository's existing conventions. Use an existing
  images or public-assets directory when one exists; otherwise create a sensible one.
  Do not hardcode asset filenames or directories in the skill output. Choose names that
  describe their role in this repository.

Keep the brief out of the README. It exists to make the visual decision deliberate.

## Choose the cover pattern from available evidence

| Situation | Cover approach |
|---|---|
| The project has a real UI or product screenshot | Lead with the current screenshot or short GIF as the main visual, then one outcome sentence and the primary CTA. Keep the screenshot real; do not generate a fake UI to replace it. |
| The project has an existing logo, mascot, or wordmark | Build an identity block around it. Use the mark as an anchor, keep the heading and promise as live text, and do not redraw the brand on a whim. |
| No product UI, but the project has a clear visual metaphor | Create a compact original mark and an editorial hero: centered or paired mark, live heading, bold promise, primary CTA, secondary links. This suits CLI tools, libraries, skills, and infrastructure projects. |
| A method or transformation is the product | Use the editorial hero plus one explanatory diagram later in the page. Show what changes with generic wireframes, and label the diagram as illustrative. |
| Very early project with no assets or tooling | Use a restrained typographic hero: live heading, promise, CTA, and a simple color or rule device. Skip a weak logo rather than invent a generic mascot. Add a TODO only when a real visual is still needed as proof. |

The mark is an identity device, not proof. An app still needs a real screenshot or GIF;
a CLI still needs real output. A generated diagram can explain a mechanism, but it must
not be dressed up as a screenshot of the product.

## Compose the first screen

Keep the project name as a live Markdown H1. Use the mark or screenshot as an accent,
not as a replacement for searchable text. A workable order is:

1. Authentic logo or a compact original mark, optional and appropriately sized.
2. Zero to two true badges, if they add useful trust. A real license badge is enough
   for many projects; do not build a badge wall.
3. Live project heading.
4. One short promise in plain language.
5. One sentence explaining what the project is and who it is for.
6. One visually dominant CTA. It can be a bold text link or a self-contained button
   asset linked to the real install or download anchor. Other links stay quieter.
7. At most a few secondary links: what it changes, how it works, docs.
8. A short scope line or the first runnable command — then the Install or Quick start
   section.

Rules that keep the cover usable:

- Keep the primary CTA visible in the first screen. Do not put a large banner or
  illustration between the promise and the install path.
- Keep the cover compact. A 128 px mark on desktop is often enough; a full-width banner
  should not push the first code block out of the top third of the README.
- Keep the H1, promise, and key action as live text or alt text. Do not trap the only
  copy of the value proposition inside an image.
- Give every image meaningful alt text. A mark's alt text can name the object and what
  it represents; a diagram's alt text states what it explains.
- Use a button image only as an enhancement, with a text link or navigation nearby. A
  reader with images blocked must still find the action.

## Generate the assets in code

Prefer deterministic, inspectable assets over one-off image generation. The agent
creates the asset that fits the repository; it does not copy a fixed file or layout.

- **Marks and icons:** author as self-contained SVG with a `viewBox`, `width`, `height`,
  and accessible `<title>`/`<desc>`. Use shapes and fills only; no external images,
  scripts, or remote fonts. Put the mark on a self-contained tile or background so it
  remains visible on GitHub light and dark themes. Avoid text inside a logo; the live
  heading supplies the wordmark.
- **Illustrations and buttons with text:** author the layout in SVG or HTML/CSS using a
  common fallback font stack. When a renderer is available, export a 2x PNG for
  consistent typography and keep the editable source beside it. If no renderer exists,
  ship the SVG with a fallback font stack and verify the text still fits. Do not add a
  heavy dependency just to export a one-off image.
- **Raster output:** export at 2x the intended display size. Set a width in the README
  without a fixed height so small screens keep the aspect ratio. Keep files small and
  avoid embedding personal data, real secrets, or unrelated metadata.
- **Screenshots and GIFs:** capture them from the actual current product. Crop to the
  relevant surface, remove personal data, and caption what the reader should notice.
  Never use a generated mock UI as proof.
- **Labels in diagrams:** keep text large enough to read at GitHub's content width
  (roughly 880–950 px). Avoid tiny fake terminal text, long paragraphs, and text that
  carries a claim not present in the README. If the meaning disappears at 375 px,
  keep the caption in the README instead of relying on the image.

Do not copy the art direction of a popular project. Use the examples only to see the
principles: a recognizable mark, a short promise, one action, and visible evidence.

## Honesty, accessibility, and theme checks

- Never invent stars, downloads, benchmarks, testimonials, compatibility claims, or
  badges to make the cover look active.
- A generated before/after diagram is an illustration of the method, not a user result.
  Say so in the caption and alt text. Use generic labels such as "Before", "After",
  "Promise", or "Proof"; do not insert real-looking fake output.
- Keep contrast strong on both themes. A transparent black mark disappears on dark
  backgrounds and a pale mark disappears on white. Test the asset on both.
- Do not rely on color alone to communicate. Pair accent color with shape, border, or
  text.
- Keep decorative motion out of the README. A static image that renders everywhere is
  better than a clever animation that fails in a feed or terminal viewer.

## Verification before reporting

When you add or change visual assets:

1. Render the first screen at desktop width and around 375 px in light and dark themes
   if the environment permits. Check that the mark is readable, the promise is clear,
   the CTA is reachable before scrolling, and no image text is clipped.
2. Check the raster images directly at their display size; do not trust the source SVG
   alone. Confirm the image files exist at every relative path used by the README.
3. Run the audit script and confirm the first code block is still in the top third and
   badge count is within the limit.
4. If a browser or renderer is unavailable, inspect the generated raster and measure
   its bounds; report the limitation instead of claiming a visual check was done.
5. Report the new asset files, what each one is for, any external provenance, and any
   remaining TODO for real screenshots or proof.

## Anti-patterns

- A bare H1 followed by paragraphs when the project could have a clear identity.
- A giant decorative banner that pushes the promise and install command below the fold.
- A logo unrelated to the product, or a generic robot, sparkle, or gradient orb.
- Baking the title, promise, or only CTA into an image with no live text equivalent.
- A generated mock UI or fake transcript presented as product evidence.
- Replacing a real logo or screenshot with a new style the repository does not use.
- A badge wall, fake status chip, or invented metric used as "trust".
- Thin strokes, tiny labels, low contrast, or assets that only work in one theme.
- Hardcoding a fixed asset filename instead of following the repository's conventions.
