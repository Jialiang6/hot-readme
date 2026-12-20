# Playbook: turning facts into a README people act on

The reader gives a README three budgets: about 30 seconds to decide whether to keep
reading, about 5 minutes to reach a first success, and a variable amount of trust
before letting code run. Every section should serve one of those budgets.

## Positioning

Write the one-sentence outcome before any section. Use this shape:

> `<Name>` helps `<specific audience>` `<achieve outcome>` without `<the usual pain>`.

Examples of the shape, not copy:

- A CLI that turns a folder of invoices into a CSV: “Extract line items from a folder
  of PDF invoices into one CSV, without uploading them to a service.”
- An agent skill for code review: “Review a pull request the way a senior maintainer
  would, before a human opens the diff.”

Tests for the sentence:

1. A reader outside the project can repeat what it does.
2. It names an audience or a situation, not “developers” or “everyone.”
3. It contains a concrete outcome, not “powerful,” “modern,” or “next-generation.”
4. Removing the project name still leaves a meaningful sentence.
5. If a competitor exists, the difference is visible in the sentence or in the next
   paragraph (“unlike X, it runs locally”).

State contrast only when true. Do not insult alternatives; explain the trade-off.

## The first screen

The first screen is everything visible before scrolling in a typical GitHub view: the
title, one to three short paragraphs, possibly badges, and a visual or command.

- **Title:** the project name, optionally a short clarifier. Avoid taglines inside H1
  longer than a few words.
- **Tagline:** the positioning sentence, under 20 words.
- **Badges:** at most four. Prefer version and license, plus CI or one community badge
  when those systems exist. A badge must be a real image that renders, from a badge
  service or a real repository asset. Never point an image at a text file, a status
  page, or a URL that returns HTML. If no real badge exists, omit badges; a plain
  license line is better than a broken badge. Status chips made locally are decoration
  and count toward the limit.
- **Primary CTA:** one action. Usually the install command or the download link. Other
  links (docs, Discord, demo) are secondary and visually quieter.
- **Visual:** a logo, screenshot, or GIF that shows the product. Prefer the thing that
  shows the result. Alt text is mandatory.
- **Identity:** a real logo, screenshot, or compact original mark that makes the page
  recognisable. Identity is not proof: a logo cannot replace a screenshot, transcript,
  or evaluation. If the page opens with only a heading and paragraphs, build a deliberate
  first screen using `references/visual-identity.md`.
- **Language link:** when `README-zh.md` ships, place `[中文](README-zh.md)` near the
  top without letting it compete with the primary CTA.
- **Warning or maturity notice:** if the project is a preview, is fork-only, or has a
  known platform restriction, say it here in one sentence. Do not bury it.

Do not put a table of contents above the value proposition. If the README exceeds
about 200 lines, put the TOC after the first screen and the primary CTA.

## Cover and visual identity

Treat the cover as a composition, not a required banner. The reader should see a
recognisable mark or product visual, the live project name, one short promise, and one
clear action before scrolling past the first screen.

- **Use what exists first.** Reuse a real logo, screenshot, mascot, or brand guide. Do
  not replace valid brand assets with a new style unless the user asks.
- **Derive new work from the subject.** When no brand asset exists, choose one concrete
  noun or action from the product and turn it into a simple original mark or typographic
  device. Avoid generic rockets, robots, sparkles, and stock AI gradients.
- **Make the agent produce the asset.** Follow the repository's asset conventions for
  directory and filenames; never assume fixed paths. Generated vector or code-rendered
  assets are preferable to decorative stock images. A mark should work on both GitHub
  light and dark themes; a text-bearing illustration should be exported at 2x and
  checked for clipping.
- **Keep copy live.** The H1, promise, and CTA must remain readable as text (or alt and
  visible navigation). Do not trap the only version of the value proposition in an
  image. A compact image button can accompany a normal link; it does not replace one.
- **Do not let the cover bury the quick start.** A logo is often enough. A large banner
  image should not push the primary CTA or the first code block out of the first screen
  and top third of the README.
- **Keep illustration honest.** A generated before/after diagram explains a method and
  must be labelled as illustrative in its caption and alt text. Never generate a fake
  product screenshot or fake terminal output as proof. Real screenshots come from the
  current product and are captioned with what to notice.

The full decision table, asset generation rules, theme checks, and verification steps
are in `references/visual-identity.md`.

## Quick start

The quick start is a contract: a reader with the stated prerequisites can reach a
working state without opening another page.

Include, in order:

1. **Prerequisites** with versions and one OS note if needed (`Node.js 20+`, `Python
   3.11+`, `Docker`, an API key).
2. **One recommended command block.** Installation and the first run can share a block
   when short. Use comments only for placeholders the user must replace.
3. **Expected output or success signal.** A line of output, a URL to open, a file
   created, or “the command exits with 0.” This tells the reader whether it worked.
4. **One next step.** A single link: configuration, a tutorial, or a second command.

Rules:

- Test every command that can run in the current environment. If it cannot run, say so
  in the final report and mark the command as unverified internally.
- Keep alternatives out of the main path. Use `<details>` blocks or a platform table
  for Windows, Nix, package managers other than the default, and container setups.
- Never use pseudo-commands or ellipses in a command the reader is meant to paste.
- If installation needs credentials, show how to get them or link directly to that
  step. Do not discover the requirement after three paragraphs.
- If there is no package yet, show the shortest path from source (`git clone`, install
  dependencies, build, run). Do not present an unpublished package as installable.

## Proof: show a result

Choose the cheapest honest proof the project has:

| Available asset | How to use it |
|---|---|
| Working UI | One current screenshot or 5–10 second GIF. Caption what the reader should notice. |
| CLI output | A short fenced transcript: command, output, next state. Keep under ~20 lines. |
| Before/after | Two panels or two transcripts with the same task; label the difference. |
| Benchmark | Table with task, dataset, baseline, metric, hardware if relevant, date, and link to method. |
| Real usage example | Input, command or prompt, output, and a link to the full case study. |

Screenshots should be current, readable at GitHub's content width, free of real
personal data, and stored in the repository. Give every image meaningful alt text.

If none of these exists, write a TODO comment naming the exact asset needed:

```html
<!-- TODO(author): add a real 20-second GIF showing `tool run demo` producing out.csv -->
```

Then describe the smallest concrete example in text. Do not fabricate a transcript or
a performance claim to fill the gap.

## Mechanism and concepts

Explain only what a user needs to trust or operate the project.

- Three to six bullets, each stating one fact: what it does, what it calls, where data
  goes, what the main constraint is.
- Introduce at most five named concepts. Define each in one sentence.
- A text diagram is enough if it clarifies the flow:

```text
input files -> parse -> rule check -> report.csv
```

- Internal architecture, algorithms, and file layout belong in a linked design doc
  unless they change how the user uses the project.

## Features, commands, and compatibility

Turn feature lists into outcomes. “Incremental cache” becomes “Re-runs only changed
files, so a 2,000-file repo finishes in seconds” only if that timing is measured;
otherwise write “Re-runs only changed files” without a number.

Use tables when there are three or more comparable items:

- **Commands:** the three to six commands people actually use, with a one-line purpose
  and a link to full reference.
- **Compatibility:** host or platform, version, install method, notes. State only
  tested combinations.
- **Packages:** package name, purpose, install target. Do not list internal packages
  without explaining why a user would install them.
- **Limits:** supported inputs, unsupported cases, known constraints.

Do not reproduce generated API reference or every configuration key. Link instead.

## Docs map

A goal → document table is the most useful navigation block in a README. Write goals
in the reader's words, not as folder names.

| I want to... | Read... |
|---|---|
| Install on Windows | [`docs/install-windows.md`](docs/install-windows.md) |
| Configure a custom provider | [`docs/providers.md`](docs/providers.md) |
| See every CLI flag | [`docs/cli.md`](docs/cli.md) |

Use five to eight rows. Every path must exist. If a document does not exist yet, do
not link it; leave a TODO comment if the gap matters.

## Trust

Trust is required when the project executes code, modifies files, reads private data,
or acts on the user's behalf.

- **Permissions:** what it reads, writes, executes, and sends over the network. A short
  table is clearer than prose when there are several permissions.
- **Data:** where data is stored, what leaves the machine, and whether telemetry exists
  and how to opt out.
- **Security:** how to report a vulnerability, and a link to `SECURITY.md` if present.
- **Limitations:** what the project is not for, known failure modes, preview status,
  unsupported platforms.
- **License:** the actual license name from the repository, not an assumption.
- **Migration:** if a predecessor exists, a short path and a link to the full guide.

Place trust after the first install (or immediately after the hero for agent plugins
and anything with elevated permissions), before contributing and community.

## FAQ and limitations

Use two to five questions that a real newcomer asks after reading the README. Do not
invent questions to repeat marketing claims. Answer in the first sentence, then add
one or two sentences if needed.

Good candidates: Does it send data anywhere? Can I use it offline? What versions are
supported? How does it differ from X? What does it not do yet? Where do I report a bug?

An honest “Not yet” answer is acceptable and reduces disappointment.

## Community, contributing, and license

- One line linking to issues, discussions, or `CONTRIBUTING.md` if they exist; do not
  paste the full guide.
- If no contribution path exists, state how to run the tests and leave a TODO for the
  author to add an issue tracker or contributing guide.
- Sponsors or contributors only if they are real and the section does not dominate.
- License: name and link to the license file if one exists. If the repository has no
  license, do not invent one; leave a TODO for the author because adoption depends on
  it.

## Growth mechanics that are honest

A README cannot make a weak product popular. It can make a good product legible and
easy to try. Focus on these levers:

1. **Discoverability:** repository description, topics, and the first paragraph use the
   words a potential user would search for. No keyword stuffing; the project name and
   category should appear naturally.
2. **Time to first result:** remove every step between “interested” and “it works.”
   Collapse alternative paths; provide a demo command or sample data if one exists.
3. **Credibility:** real screenshots, reproducible numbers, clear permissions, exact
   license, limitations, and links to working docs. Remove every unverifiable claim.
4. **Shareability:** one image or output that makes the result obvious when pasted into
   a chat. Caption it so the value survives without context.
5. **Fit:** compatibility and migration sections answer “will it work with what I
   already have?” This converts evaluations into trials.
6. **Localization:** write `README.md` in English by default and ship a complete
   `README-zh.md` in Simplified Chinese. Link the pair near the top of both files
   (`[中文](README-zh.md)` in `README.md`, `[English](README.md)` in `README-zh.md`).
   Translate meaning, not code: keep commands, paths, identifiers, links, and product
   names unchanged. If the user explicitly requests a different primary language,
   honor it and still provide Chinese unless they opt out.
7. **Language and voice:** direct, active, second person. Short paragraphs. Concrete
   nouns. Personality is optional and should follow the product's own voice; never add
   jokes to compensate for missing substance.

Do not use fake urgency, forged social proof, invented download numbers, fake
testimonials, or a waitlist as the only action for an open-source project.

## Scanability

- Make the H2 list readable as an outline of the project. A reader should be able to
  find Quick start, Docs, and Security without searching.
- Start each paragraph with its point. One heading per idea.
- Use bullets for parallel items, tables for comparisons, and prose for explanation.
  Do not turn a paragraph into a bullet list.
- Bold the few phrases that matter; do not bold entire sentences.
- Keep code fences short. Put long output in a linked doc or trim it.
- For files over roughly 200 lines, add a table of contents after the first screen.

## Rewriting an existing README

1. Read the current README and list every fact, command, link, warning, and unique
   detail. Treat this as source material equal to the code.
2. Verify commands and links. Mark stale or broken ones; do not silently keep or delete
   them without a note.
3. Decide the archetype and order. Map each existing block to: keep, rewrite, move to
   an existing docs page, or collapse under `<details>`.
4. Do not delete unique valid content unless a destination (existing doc or user
   confirmation) exists. If no docs directory exists, keep deep content under a final
   “Reference” heading or collapsed details and flag it in the report.
5. Preserve exact license text references, security contacts, and migration warnings.
6. After drafting, diff mentally: every old fact must be somewhere in the new README
   or a linked destination.
7. Create or update `README-zh.md` in the same pass, keep its facts and commands in
   sync, and maintain the language links near the top of both files.

## Anti-patterns

- Opening with “About us,” company history, or a mission statement.
- A bare H1 followed by paragraphs when the project could have a clear, compact
  identity.
- A decorative banner or generated diagram that pushes the promise, CTA, or install
  path below the first screen.
- A generated mock UI, fake transcript, or fake metric presented as real evidence.
- A badge wall, a wall of logos, or a star-history chart where the value proposition
  should be.
- A feature dump with no audience, outcomes, or evidence.
- Installation buried below a feature tour or split across ten equal options.
- Commands that were never run, omit prerequisites, or have no expected result.
- Visible placeholders: `TODO`, `TBD`, `Lorem`, `YOUR-ORG`, `<insert here>`, fake URLs.
- Architecture first, runnable example never.
- Copying the entire documentation site into the README.
- A waitlist or newsletter as the only CTA for an open-source project.
- No license, or a license named without checking the repository.
- Hype adjectives without a number or source.
- A giant contributor list or sponsor wall before the docs.
- A table of contents above the first screen.
- A screenshot with no caption, stale UI, or readable personal data.
- “Coming soon” roadmap used to fill missing functionality.
