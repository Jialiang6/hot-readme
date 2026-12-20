# Archetypes: structure follows the reader's first question

Pick one primary archetype from the repository, not from ambition. A project can be
several things; write for the reader most likely to arrive at this README. Secondary
audiences get one sentence and a link, not a second landing page.

## How to choose

| Evidence in the repository | Archetype |
|---|---|
| `bin` in a manifest, `argparse`/`click`/`cobra`/`clap`, a shell installer, commands documented in help output | CLI / developer tool |
| Published package with an import path, exported functions/classes, API reference, “install via npm/pip/cargo” | Library / SDK |
| Screenshots of a UI, download links for an app, Docker Compose for a service, hosted product URL | App / desktop / service |
| `SKILL.md`, plugin manifest, marketplace metadata, “works with Claude/Cursor/Codex”, install instructions per host | Agent plugin / skill |
| Core abstractions and an ecosystem of plugins, a runtime or protocol others build on | Framework / platform |
| Model weights, dataset files, evaluation tables, inference snippet, training card | Model / dataset |

When two fit, choose the one that owns the first success. If the first success is
`pip install` + an import, it is a library even if a CLI exists. If unsure, use CLI and
record the assumption.

## Universal section catalog

Only use the blocks the project can fill with facts:

1. Hero — name, one-sentence outcome, primary CTA, up to four true badges, and a
   deliberate identity device (existing brand asset, real visual, or original mark;
   not necessarily a banner)
2. Problem / why this exists
3. Quick start — prerequisites, commands, expected result, next step
4. Proof — screenshot, GIF, transcript, before/after, or evaluation
5. How it works — the mental model needed to use it
6. Reference summary — commands, API surface, compatibility, packages
7. Docs map — goal → link table
8. Trust — permissions, data, security, limitations
9. Migration — only when a predecessor exists
10. FAQ — real questions
11. Community, contributing, license

## 1. CLI / developer tool

**Reader's question:** “How do I run this, and what will I see?”

**Order:** Hero with the install one-liner → Quick start (prerequisite, install, run,
expected output, next step) → See it work (real terminal transcript) → Why/outcomes →
Common commands table → Configuration/compatibility → How it works (only if
non-obvious) → Docs map → Permissions/security if it touches local files or network →
FAQ/limitations → Contributing and license.

**Length:** 100–250 lines.

**Required proof:** one real terminal session showing input and output. A GIF is better
for interactive tools.

**Skeleton deltas from the Lite Path:** put the primary install command immediately
after the hero; the first H2 is Quick start; replace “What you get” with a compact
command table and a link to full flag reference.

**Avoid:** burying install after a feature tour; listing every flag; “simply run”
without prerequisites; showing commands without their output.

## 2. Library / SDK

**Reader's question:** “What does the code look like, and will it work in my stack?”

**Order:** Hero and install line → Minimal working example (5–15 lines, import through
result) → Install with supported versions → Why/use cases → Three to six recipes →
API/docs map → Compatibility/support matrix → How it works only for non-obvious
concepts → Community and license.

**Length:** 100–220 lines.

**Required proof:** a runnable example with the actual output or return value. If the
example requires credentials or a service, show the smallest offline path first.

**Skeleton deltas:** place the code example before the feature list; keep prerequisites
next to install (`Node 20+`, `Python 3.11+`); link to generated API reference instead
of summarizing every method.

**Avoid:** pseudo-code presented as runnable; a wall of classes; omitting the expected
output; treating a CLI user as the primary reader when the package is the product.

## 3. App / desktop / service

**Reader's question:** “What does it look like, and how do I get it running on my
machine or account?”

**Order:** Hero with a real screenshot or GIF and one outcome sentence → Primary
download/open CTA → Platform/version table → First run → Features as outcomes with
visuals → Privacy, data, and security → Pricing/plan only if applicable and clear →
FAQ/troubleshooting → Docs, community, license.

**Length:** 80–200 lines.

**Required proof:** an authentic screenshot or short GIF of the current interface. A
logo alone is not proof.

**Skeleton deltas:** lead with the visual, not the architecture; give one recommended
download and put other platforms in a table; state where data is stored and what
leaves the device.

**Avoid:** feature adjectives without screenshots; download links mixed into prose;
hiding account or data requirements; using marketing copy that the UI does not match.

## 4. Agent plugin / skill

**Reader's question:** “Will this work in my agent, what does it change, and what is
it allowed to do?”

**Order:** Hero naming the capability and the supported agent category → Compatibility
table (host, minimum version, install method) → Install for the primary host plus
collapsible/secondary host sections → Usage example (the prompt or trigger, then the
observable result) → What is inside (skills, commands, hooks) → Permissions, tools,
network, and data handling → Limitations → Docs map → Contributing and license.

**Length:** 120–300 lines.

**Required proof:** a compatibility table with version floors, plus a real trigger →
result transcript. If no host matrix exists, state only the hosts that were tested.

**Skeleton deltas:** compatibility and safety move directly after the hero or first
install, never to the bottom; install commands must name the host; usage must show how
the capability is triggered, not only that it exists.

**Avoid:** “works with any agent” without versions; install commands without a host
context; no mention of permissions or side effects; listing internal prompt files
without explaining the user-visible effect.

## 5. Framework / platform

**Reader's question:** “What is the mental model, and what does a minimal working app
look like?”

**Order:** Hero → Problem being solved → Minimal working example → Concept model (three
to five terms explained in plain language) → How the pieces fit → Ecosystem/plugins →
Production concerns (configuration, scaling, security, observability) → Docs map →
Community and license.

**Length:** 150–400 lines.

**Required proof:** a minimal project that runs end to end, plus a benchmark or
comparison only when it states methodology.

**Skeleton deltas:** example before architecture; replace the single “How it works”
section with “Concepts” and “How the pieces fit” when the reader must learn a vocabulary;
add an ecosystem table if integrations are a real reason to choose the framework.

**Avoid:** opening with an architecture diagram and no runnable example; explaining
internals before the reader can build anything; claiming speed without methodology.

## 6. Model / dataset

**Reader's question:** “How good is it, on what tasks, and under what license?”

**Order:** Hero (task and scope, not “state of the art”) → Results table with benchmark,
baseline, dataset, and evaluation method → Quick usage (install plus minimal inference
or loading snippet) → Capabilities and limitations (languages, modalities, safety,
known failure modes) → Data/training provenance if available → License and citation →
Links to model card, paper, and community.

**Length:** 80–220 lines.

**Required proof:** a real evaluation table with baselines and method/source; a usage
snippet with the expected output.

**Skeleton deltas:** results come before features; limitations are mandatory; include
license and citation exactly as the repository states; do not call a model “best” or
“SOTA” without a dated, sourced comparison.

**Avoid:** headline scores without baselines or methodology; hiding license
restrictions; omitting hardware/memory requirements for local use; inventing benchmark
results from memory.

## Maturity calibration

**Early project (pre-1.0 or few users):** 60–120 lines. Include hero, quick start, one
demo or marked TODO, honest limitations, docs links, license. Omit social proof,
testimonials, ecosystem, roadmap. Do not pad with sections that have no content.

**Growing project:** add recipes, compatibility matrix, FAQ, permissions/security,
migration guide if a real predecessor exists. Keep docs as the source of depth.

**Mature project:** add a table of contents only when the file exceeds roughly 200
lines, a docs map, security reporting, and ecosystem links. Delete stale sections and
move historical notes to a changelog or docs.
