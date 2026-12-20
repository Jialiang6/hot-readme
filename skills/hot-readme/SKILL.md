---
name: hot-readme
description: Write, rewrite, or audit a project README so a stranger understands the value in 30 seconds, reaches a first success in 5 minutes, trusts what they read, and sees a recognisable first screen. Use when asked to create or improve a README, prepare an open-source launch, or make a repository easier to adopt ("write a README", "improve our README", "audit this README", "帮我写 README", "优化 README"). Covers CLI tools, libraries, apps, agent plugins/skills, frameworks, and models. Not for full documentation sites, API reference pages, or release notes.
metadata:
  version: "3"
---

# Hot README

A README is a landing page and a router, not a manual. It must answer, in order:
what is this, why should I care, how do I try it, why should I trust it, and where
do I go next. Optimize for adoption, not hype. Never invent evidence to look popular.

You produce an edited `README.md`, its Simplified Chinese translation `README-zh.md`,
and a short report of gaps. If the user asks for a draft only or the repository is
read-only, return both Markdown files instead of writing them.

## Hard rules

1. **No invented facts.** Stars, download counts, benchmarks, testimonials, user
   counts, performance numbers, and compatibility claims must come from the repository
   or the user. If proof is missing, write an HTML comment for the author:
   `<!-- TODO(author): add real before/after terminal output for `tool run` -->`.
   Never leave a fake value, `Lorem`, `YOUR-ORG`, or `example.com` in visible text.
2. **One road to first success.** A quick start has prerequisites, one recommended
   command sequence, the expected result, and a next step. Alternate platforms go in
   collapsible details or a separate table, not in the main path.
3. **Earn the first screen.** Within the first 30 lines include the project name, a
   one-sentence outcome for a named audience, and the primary install/run CTA. Keep
   badges to four or fewer. Put the first code block in the top third of the file.
4. **Show before explaining.** Place a real example, screenshot, GIF, transcript, or
   benchmark before the architecture or mechanism. If none exists, leave a TODO
   comment and describe the smallest concrete example instead of inventing one.
5. **Route, do not duplicate.** Link to deep docs, guides, and API reference. A README
   should stay readable in a few minutes. Move detail out rather than deleting it:
   preserve unique facts from an existing README and link to where the depth lives.
6. **Do not overwrite valid work.** Read the existing README first and keep every
   accurate fact, command, and link that is still true. Ask only when a conflict blocks
   the structure; otherwise record the assumption in the final report.
7. **Default to English, ship Chinese too.** Write `README.md` in English unless the
   user explicitly asks for another primary language. Unless the user opts out, also
   write a complete `README-zh.md` in Simplified Chinese and link the pair near the top
   of both files: `[中文](README-zh.md)` in `README.md` and `[English](README.md)` at
   the top of `README-zh.md`. Translate the prose, not the code: keep commands, paths,
   badges, links, and product names unchanged, and mirror the same structure and
   assets.
8. **Make the first screen recognisable.** A bare heading and paragraphs are not a
   cover. Reuse the project's real logo, screenshots, or brand assets when they exist.
   When they do not, create a compact original identity from the project's own subject,
   keep the heading and promise as live text, and keep one primary CTA reachable. Never
   let visual work invent evidence or bury the install path. See
   `references/visual-identity.md`.

## Workflow

### 1. Build a fact sheet first

Read the repository; do not rely on the project name. Check whichever exist:

- manifests and build files (`package.json`, `pyproject.toml`, `Cargo.toml`, `go.mod`, `Makefile`);
- entry points, CLI help/`--help`, exported API, and `examples/` or `demo/`;
- `docs/`, existing README, `CONTRIBUTING`, `SECURITY`, `LICENSE`, CI workflows;
- screenshots, GIFs, diagrams, benchmark files, and test commands that actually run;
- the user's own description if they supplied one.

Record only: name, one-sentence outcome, audience, problem/alternative, install and run
commands, prerequisites, real features, compatibility, proof assets, license. Anything
not found is a gap, not a reason to guess.

### 2. Classify the project

Pick the closest archetype and a maturity level (early, growing, mature). If unsure,
use CLI/tool and say so in the report.

| Archetype | Reader's first question | Default order | Typical length |
|---|---|---|---|
| CLI / developer tool | How do I run it? | Hero → outcome → quick start → demo → how it works → command/config table → docs → license | 100–250 lines |
| Library / SDK | What does the code look like? | Hero → minimal working example → install → common recipes → API/docs map → compatibility → community | 100–220 lines |
| App / desktop / service | What does it look like? | Hero + screenshot/GIF → download/install → first run → features as outcomes → privacy/trust → FAQ | 80–200 lines |
| Agent plugin / skill | Will it work in my agent? | Hero → what changes → host compatibility → install per host → usage example → permissions/safety → docs | 120–300 lines |
| Framework / platform | What is the mental model? | Hero → problem → minimal example → concept model → ecosystem/plugins → production concerns → docs | 150–400 lines |
| Model / dataset | How good is it and how do I use it? | Hero → claim + real eval table → quick usage → limitations → license/citation | 80–220 lines |

Early projects should sit at the low end and omit empty sections rather than fill
them with aspiration. Mature projects can grow only by routing to real docs.

### 3. Choose the section order

Use the archetype order. A stronger model may reorder for a specific project only when
it serves one of these rules, and should note the reason:

- proof belongs before mechanism;
- permissions, security, and data handling belong right after the first install;
- the docs map belongs after the reader has seen the value, not at the top.

Do not add a section because a template has it. A section with nothing real to say is
removed or collapsed into a sentence. If you cannot load or reliably apply the
references, use the fixed Lite Path in step 6 instead; do not improvise a weaker
structure.

### 4. Draft with concrete rules

**Hero.** Title, one sentence in this shape: `<Name> <does what> for <whom> without
<pain>`. Keep it under 20 words. No "next-generation", "revolutionary", or "blazingly
fast" without a number and a source. Add at most four badges (version, license, CI,
community) and one primary CTA. A badge must be a real image from a badge service or a
real repository asset; never point an image at a text file or status page to imitate
one. A real demo or screenshot is better than a decorative banner.

**Visual identity.** If the page currently opens with only an H1 and paragraphs, or the
user asks for a more attractive cover, build a deliberate first screen. Do not assume
fixed filenames, directories, or a banner: inspect existing brand assets and repository
conventions first, then create the smallest original asset that helps recognition. Use
an existing logo or real screenshot when one exists. Otherwise derive one concrete
visual idea from the product, choose a restrained palette and a short promise, and
generate the mark, button, or explanatory diagram yourself. Keep the Markdown H1 and the
promise live, make one CTA dominant, and keep the cover compact enough that the first
code block remains in the top third. A generated diagram is illustrative and must be
labelled as such; never present generated UI as a real screenshot. Read
`references/visual-identity.md` for the decision table, generation rules, and checks.

**Language.** Write `README.md` in English by default and a full Simplified Chinese
translation in `README-zh.md`. Put the language link near the top of each file:
`[中文](README-zh.md)` in the English README and `[English](README.md)` in the Chinese
one. The translation keeps the same section order, commands, paths, links, badges, and
visual assets; code, flags, and product names stay unchanged.

**Quick start.** Use numbered steps only when order matters. Include the supported
prerequisite versions, the exact command block, a short expected output or success
signal, and one next step. Test commands when the environment allows. Mark anything
unverified in the final report.

**Proof.** Show one concrete result: a screenshot with a caption naming what to notice,
a before/after, a terminal transcript, or a benchmark with dataset and method. Real
numbers only. A benchmark without methodology is a claim, not proof.

**How it works.** Three to six bullets or a small text diagram. Explain the concept a
reader needs to use the project, not the internal architecture. Link to a design doc
for depth.

**Features and commands.** State outcomes ("extracts invoices from a folder"), not
adjectives ("powerful parsing"). Use a table for three or more comparable items. Do not
list every flag; link to reference docs and show the three commands people actually use.

**Docs map.** A short goal → link table is the highest-value navigation device:
"Install on Windows", "Configure providers", "API reference". Link to files that exist.

**Trust.** When code runs locally, touches files, or acts as an agent, state
permissions, network behavior, data handling, security reporting, and known limits.
When the project is licensed, name the license. Add migration guidance only if there is
a real predecessor.

**FAQ and limitations.** Answer two to five questions a new user actually asks. An
honest limitation builds more trust than a feature list and prevents support noise.

**Community and contributing.** One line each for issues, discussions, contributing
guide, and sponsor links if real.

### 5. Verify, then score

Run the mechanical audit. Replace the path if the skill is installed elsewhere:

```bash
python3 "${SKILL_DIR:-skills/hot-readme}"/scripts/audit_readme.py README.md
python3 "${SKILL_DIR:-skills/hot-readme}"/scripts/audit_readme.py README-zh.md
```

Fix every FAIL. Use `--json` for machine-readable output. Then verify by hand:

- confirm `README.md` and `README-zh.md` both exist and link to each other near the
  top; confirm the Chinese file is a faithful translation with unchanged commands,
  paths, identifiers, and links;
- execute every runnable command, or label it unverified in the report;
- confirm every relative link and image path exists in both README files;
- confirm every number, claim, badge, and compatibility statement traces to the fact
  sheet;
- when visual assets were added or changed, inspect them at desktop and mobile widths
  in light and dark themes, check for clipped text, and confirm the first CTA and code
  block were not pushed out of the first screen / top third;
- confirm no visible placeholder remains; TODO comments are allowed and must be listed
  in the final report.

Read `references/quality-gate.md` when available and score the result out of 10. Pass
at 8 or higher with no zero on positioning, quickstart, or truthfulness. If below,
revise once; if still below, report what is missing rather than claiming completion.

### 6. Lite Path (small models or when references are unavailable)

Use this fixed skeleton if you cannot reliably apply the references or if the project
is small and early. It is the same quality bar, not a fallback excuse. Replace the
bracketed guidance with facts; remove a section only when the repository gives it
nothing real to say.

````markdown
<Optional: a compact real screenshot or an original mark, self-contained for light and dark themes.>

# <Name>

<One sentence: what it does, for whom, and the outcome or pain it removes.>

<Primary install/run CTA — one command or one link.>

<Optional: up to four badges, if the repository already has them.>

## Quick start

1. <Prerequisite with version, if any.>
2. Run:

   ```bash
   <install command>
   <run command>
   ```

3. Expect: <one-line success signal>. Next: <one link or command>.

## See it work

<One real result: screenshot/GIF with caption, transcript, or example input → output.
If no asset exists, write: <!-- TODO(author): add a real demo asset showing ... --> and
describe the smallest example in text.>

## How it works

- <Three to six facts about the mechanism a user needs to understand.>

## What you get

<Three to eight outcomes or a table of commands/features. Link to the reference.>

## Documentation

| I want to... | Read... |
|---|---|
| <goal> | [<title>](<path that exists>) |

## Security and limitations

<Permissions, data, known limits, security contact. Omit only when genuinely not
applicable.>

## FAQ

**<Real question?>**<br> <Direct answer.>

## Contributing and license

<How to run the tests. Link to CONTRIBUTING or the issue tracker if they exist;
if not, add an author-only comment asking for the link. Name the license from
the repository.>
````

Also produce `README-zh.md` as a complete Simplified Chinese translation of the
skeleton. Add `[中文](README-zh.md)` near the top of `README.md` and
`[English](README.md)` at the top of `README-zh.md`, keeping commands, paths, and
product names unchanged.

For the Lite Path, use an existing logo or real screenshot when the repository has one.
If it has none and the page reads as a bare heading, create a small original mark or
typographic device using the rules in `references/visual-identity.md` (or the short
version above), follow the repository's asset conventions, and keep it compact so the
first code block stays in the top third. Do not hardcode a fixed directory or filename;
choose the path from the repository layout.

For archetype-specific changes without the references:

- **Library/SDK:** put a five-to-fifteen-line working example immediately after the
  hero; install comes before recipes; show the import and the output.
- **App:** lead with a real screenshot or GIF; give a platform/version download table,
  then first-run steps, then privacy and data handling.
- **Agent plugin/skill:** immediately state supported hosts and versions; show the
  install command for the primary host; include a trigger/usage example and a
  permissions/safety section before contributing.
- **Framework/platform:** show one minimal working example before the concept model;
  explain the core abstractions in plain language; list plugins/ecosystem separately.
- **Model/dataset:** lead with the task and a real evaluation table including the
  benchmark and baseline; state limitations and license/citation requirements.

### 7. Report back

Report in under 150 words: what files were written (`README.md` and `README-zh.md`),
audit results for both, which commands were actually executed, and any remaining TODO
assets or questions. Do not claim success if a check was skipped.

## Reference map

Load only when needed; the Lite Path above works without them.

- `references/archetypes.md` — full section orders, length targets, and required proof per project type.
- `references/visual-identity.md` — cover decisions, original mark and diagram generation, theme/accessibility checks, and anti-patterns.
- `references/playbook.md` — section-by-section writing patterns, growth mechanics, localization, and anti-patterns.
- `references/case-study.md` — structural analysis of seven high-performing READMEs and what transfers.
- `references/quality-gate.md` — the 10-point rubric and final checklist.
- `examples/minimal-cli.md` — a complete README that passes the Lite Path gates.
