# Case study: what seven adopted READMEs do

Snapshot of public READMEs inspected in December 2026: OpenClaw, Hermes Agent, Pi
(root and coding-agent package), DeepSeek Harness, REA, Ponytail, and Superpowers.
Line counts are approximate and include blank lines. The purpose is structural, not
to judge the products or copy their voice.

## At a glance

| Project | Shape | Length | Opening move | Most instructive section |
|---|---|---:|---|---|
| OpenClaw | Self-hosted chat assistant | ~200+ lines | Outcome tagline, badges, install and onboarding immediately | Goal-to-doc table; security before development |
| Hermes Agent | Self-improving agent app/CLI | ~275 lines | Banner, one-line identity, store and install badges | OS-segmented install with dedicated troubleshooting; migration from a predecessor |
| Pi | Minimal agent harness | Root ~215, package README ~95 | Two badges, contributor warning, one-sentence identity | Packages table; permissions and containerization; explicit omissions |
| DeepSeek Harness | Plugin-based agent harness | ~77 lines | Name, one-line description, doc/paper links | A complete README in under 80 lines: run, support, contribute, cite |
| REA | Reverse-engineering agent | ~220 lines | Logo, tagline, star/download badges, CTA badges, hero image | Six real cases with prompts, images, and playable/case-study links |
| Ponytail | “Lazy senior dev” agent skill | ~250 lines | Persona story, status chips, benchmark image | Before/after screenshots, review/audit examples, per-agent install |
| Superpowers | Skills-based development methodology | ~400 lines | One-sentence definition, then table of contents | Host-specific installation for ~18 agents; skills catalog; telemetry disclosure |

## What repeats across all seven

### 1. The first screen answers “what, for whom, why” before history

Every README opens with a name and a compact identity. None starts with company
background, a mission statement, or a roadmap. OpenClaw states ownership (“on your
devices, in your chats”), Hermes states the learning loop, Pi states “minimal,
extensible,” DeepSeek states “everything is a plugin.” The claim is short enough to
quote.

The supporting devices vary: badges, a logo, a banner, a hero screenshot. They are
decoration around the claim, never a replacement for it. Nor are they interchangeable
with proof: a mark creates recognition, while a screenshot, transcript, or evaluation
creates evidence. Pi keeps its opening almost entirely typographic; REA and OpenClaw
build a memorable first screen around a mark. In both cases the promise remains
readable without the image.

### 2. Quick start is a first-class section, not an appendix

Installation appears near the top in every project that a reader can run. The primary
path is one command or one clear sequence. Alternatives (Windows, Nix, Docker, other
hosts) are separated into subsections, details blocks, or tables. Hermes puts three
install cards together and then gives OS-specific commands with a dedicated
troubleshooting subsection. Superpowers gives each supported host its own heading
because host installation genuinely differs.

DeepSeek Harness shows the minimum viable version: a developer-preview warning, two
ways to run, and a link to docs. That is enough because everything else is already
documented elsewhere.

### 3. The README is a router, not the documentation

The strongest READMEs link aggressively instead of explaining everything. OpenClaw
uses a goal-to-doc table. Hermes uses a documentation index table. Pi lists packages
in a table and sends configuration, OAuth, and policy details to separate docs.
DeepSeek links a contribution guide, architecture references, and papers.

Rule of thumb: if a section needs more than a screen to explain, it belongs in
`docs/` with a link from the README. The exception is information required to try or
trust the project safely — quick start, permissions, limitations.

### 4. Proof comes before mechanism

REA devotes a large block to six showcases — each has an image, the prompt used, and
a link to the result or case study — before a short “How REA works” section. Ponytail
opens with benchmark numbers, then before/after and review/audit screenshots, then
explains the prompt. Pi and Hermes are less visual but still show concrete modes and
commands before deeper architecture.

Readers believe a result more readily than a description of the engine. One real
transcript or screenshot is worth several paragraphs of adjectives.

### 5. Segment by environment, but keep one default path

Hermes separates Linux/macOS/WSL from native Windows and adds antivirus
troubleshooting for a known Windows failure. Superpowers separates every agent host.
Ponytail gives per-agent install commands and notes a sourcing caveat. In each case,
the segment exists because the steps genuinely differ; the README still presents a
primary recommendation rather than a flat list of twenty equal options.

### 6. Trust and safety appear once the reader can act

OpenClaw's Security section sits right after the architecture overview and before
development. Pi states that the CLI inherits launcher permissions and outlines
sandbox/container patterns. REA has a responsible-use and licensing disclaimer.
Hermes names a migration path from OpenClaw. Superpowers discloses telemetry and its
opt-out. This is the difference between “it runs” and “I am willing to let it run.”

### 7. Tables and headings carry the skim path

Headings in these READMEs are concrete: “Quick Install,” “Showcases,” “What you can
analyze,” “Permissions & Containerization.” A reader can outline the whole project
from the H2s. Tables are used for goal → doc, host → install, client mode → command,
and package → purpose. Superpowers, the longest README, adds a table of contents;
that is appropriate only because its install section is a reference for many hosts.

### 8. Differentiation is explicit

Pi says it deliberately omits sub-agents and plan mode. OpenClaw emphasizes local
ownership and chat integration. Ponytail sells restraint (“Half the code. And yet
better.”). DeepSeek positions on plugin extensibility. A reader can finish the
sentence “unlike the alternative, this project is…” — that sentence is doing real
work.

## What does not transfer

- **Persona and jokes.** Ponytail's persona is a deliberate brand with a pay-off in
  the product name. A generic project copying it reads as noise. Use personality only
  when it fits the product and the evidence is still present.
- **Waitlist and launch banners.** Ponytail's banner drives a waitlist. An open-source
  project whose only CTA is a waitlist has no quick start; do not copy the banner
  without the runnable path.
- **Benchmark charts without method.** A chart is only useful when the dataset,
  baseline, and conditions are stated or linked. If the repository has no honest
  evaluation, show a real workflow example instead.
- **Badge walls and star-history charts.** They signal momentum to some readers but do
  nothing for understanding. Use a small number of true badges; never fake or omit
  the underlying release/CI infrastructure to imitate them.
- **A contributor wall on a new project.** It adds little for a stranger and pushes
  the useful content down. Community proof should follow the substance.
- **Copying a reference cover's art direction.** A mascot banner, square logo, or
  minimal wordmark belongs to its product. Reuse the repository's real brand assets when
  they exist; otherwise create a simple identity from this project's own subject, and
  keep the copy live.
- **Eighteen host headings.** Only make installation this long when the project truly
  supports that many hosts. Otherwise one primary host plus a compatibility table is
  clearer.

## Design consequences for this skill

1. Section order should follow the project archetype, not one universal template.
2. A quick, runnable first success is mandatory; everything else can be shorter.
3. Proof assets are a first-class input. If absent, the README must not invent them.
4. Trust information belongs near installation for anything that executes code.
5. Short READMEs are legitimate when documentation exists elsewhere. Length is a
   routing decision, not a quality signal.
6. The highest-leverage edits are usually: rewrite the hero, build a compact visual
   identity when the opening is generic, put a tested quick start near the top, add one
   real example, replace a feature wall with a goal → doc table, and state limitations
   honestly.
7. Visual identity is a decision, not a fixed asset list. Reuse existing brand assets
   or derive an original mark, diagram, or typographic device from the project's own
   subject. Keep it small enough that the promise, CTA, and first command still lead.
   An illustrative diagram must be labelled as illustrative, not passed off as proof.
