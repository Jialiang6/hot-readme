<p align="center">
  <img src="assets/logo.svg" width="128" height="128" alt="hot-readme mark: a README page with a burning corner">
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/github/license/Jialiang6/hot-readme?label=license&color=FF4B24&style=flat-square" alt="MIT license"></a>
</p>

# hot-readme

**Your README has ten seconds. Make them count.**

hot-readme is an AI skill for maintainers that turns a README into a clear first step:
what this is, who it is for, how to try it, and why to trust it. It does not invent
benchmarks, download counts, or testimonials.

<p>
  <a href="#install"><img src="assets/install-cta.png" width="260" alt="Install the skill"></a>
</p>

[中文](README-zh.md) · [Install](#install) · [What it changes](#what-it-changes) · [How it works](#how-it-works) · [Documentation](#documentation)

It covers CLI tools, libraries, apps, agent plugins and skills, frameworks, and models.
Plain Markdown and one Python script; any agent that can read a `SKILL.md` can use it.

## Install

Prerequisite: `SKILLS_DIR` set to the skills directory your agent reads, and Python 3
for the audit script.

```bash
git clone https://github.com/Jialiang6/hot-readme.git
cd hot-readme
cp -r skills/hot-readme "$SKILLS_DIR"/
python3 skills/hot-readme/scripts/audit_readme.py --help
```

Expect the audit script's usage message and exit code `0`. Next: [use the skill](#use-it).

Alternatively, hand your agent [`SKILL.md`](skills/hot-readme/SKILL.md) and its
`references/` folder directly. There is nothing else to install.

## Use it

Ask your agent to write or rewrite a README:

```text
Write a README for this project. Use the hot-readme skill.
```

Or point it at an existing file:

```text
Audit README.md with hot-readme and fix every failure.
```

Expect a revised `README.md`, a Simplified Chinese `README-zh.md`, and a short report
of gaps and missing proof assets. If the repository is read-only, the skill returns both
Markdown files instead of writing them.

You can also run the mechanical checks yourself:

```bash
python3 skills/hot-readme/scripts/audit_readme.py README.md
python3 skills/hot-readme/scripts/audit_readme.py README.md --json
```

The script exits with `0` when there are no failures, `1` when it finds failures, and
`2` when the file is missing. It does not touch the network and does not run any
project commands. Its output on this repository:

```text
$ python3 skills/hot-readme/scripts/audit_readme.py README.md
README.md: PASS (0 fail, 0 warning)
  stats: 196 lines, 10 H2 sections, 6 code blocks, 1 badges, 4 images, 0 author TODOs
```

## What it changes

Most READMEs start with a mission statement and a feature list. That is usually not
what a visitor needs. They tend to ask four simpler questions: what is this, is it for
me, how do I try it, and why should I trust it? The skill rebuilds the page around
those questions.

![Illustrative before-and-after diagram: a wall of text hides the answer, while the revised first screen leads with what this is, how to try it, proof, and a route to docs](assets/first-screen.png)

*An illustration of the method, not a screenshot: the answer moves to the top, and the
first action arrives with it.*

- It writes the primary `README.md` in English by default and ships a complete
  `README-zh.md` Chinese translation linked from the top of both files.
- It opens with a concrete outcome for a specific audience instead of a slogan.
- It gives one tested path to a first success near the top.
- It shows a real result before explaining how the project works.
- It links to deeper documentation instead of pasting a manual into the README.
- It spells out permissions, limits, and the license when code is involved.
- When proof is missing, it leaves a note for the author instead of inventing a number.

A README will not save a product nobody wants. It can make a useful project easy to
understand, try, and recommend. That is the part this skill focuses on.

## How it works

The skill follows the same five steps every time:

1. **Collect facts first.** Read manifests, entry points, examples, docs, license,
   screenshots, and the existing README. Only verifiable facts make it into the draft.
2. **Pick the project type.** Choose one of six archetypes and a maturity level. The
   archetype decides section order and length, not a single template for everything.
3. **Write the page.** Draft the opening, quick start, proof, explanation, docs map,
   and trust sections using the rules in the references. If the opening is only a
   heading and paragraphs, build a compact visual identity from the project's own
   subject instead of assuming a fixed banner or asset path.
4. **Check the result.** Run every command that can run, verify every relative path,
   and pass the audit script.
5. **Score and revise.** A ten-point rubric decides whether the draft is done. If it
   scores low, the skill revises it; missing evidence is reported, not hidden.

If a model can follow the references reliably, it gets the full playbook. Smaller
models, or any model in a hurry, can use the Lite Path inside `SKILL.md`: a fixed
skeleton, explicit fallback rules, and the same hard checks. The quality bar stays the
same either way.

## Permissions and safety

- The skill reads the target repository's manifests, docs, existing README, and assets
  before drafting.
- It writes `README.md`, `README-zh.md`, and optional visual assets inside that
  repository. Your agent's file permissions and approval prompts still apply.
- The bundled audit script is offline and read-only: it does not access the network or
  run project commands.
- The skill does not fabricate proof. When a screenshot, transcript, or benchmark is
  missing, it leaves an author-only HTML comment and lists the gap in the final report.
- Nothing here includes telemetry or a hosted service; the skill is plain Markdown,
  local visual assets, and one Python script.

## Quality gates

Every result has to pass these checks:

- No invented numbers, benchmarks, testimonials, or compatibility claims.
- No unfilled template text visible to readers. Missing assets get an author-only
  comment and are listed in the final report.
- One recommended path to a first success, including prerequisites and an expected
  result.
- The first code block appears in the top third of the README.
- Four or fewer badges, and each one comes from a real source.
- The first screen has a deliberate visual identity, and any generated diagram is
  labelled as illustrative rather than shown as a real screenshot.
- The primary README is in English by default, with a linked Chinese translation in
  `README-zh.md`.
- Every relative link and image path exists.
- The audit script reports zero failures for both README files.
- The ten-point review scores at least eight, with positioning, quick start, and
  truthfulness required to pass.

## Limits

The audit script checks mechanics, not meaning. It cannot tell whether a claim is
true, whether a screenshot is current, or whether the chosen structure fits the
audience. Those calls stay with the agent and the author, using the rubric and the
repository's own facts.

The skill does not fabricate screenshots, benchmarks, or social proof. It can create
original marks and explanatory diagrams, but real product screenshots must come from
the running product. When the repository has no proof asset yet, the skill marks the
gap and describes the smallest real example instead.

## Documentation

| I want to... | Read... |
|---|---|
| Understand the research behind the rules | [Case study of seven READMEs](skills/hot-readme/references/case-study.md) |
| Choose a structure for my project type | [Archetypes](skills/hot-readme/references/archetypes.md) |
| Design a cover and original visual identity | [Visual identity](skills/hot-readme/references/visual-identity.md) |
| See section-by-section writing patterns | [Playbook](skills/hot-readme/references/playbook.md) |
| Score a README and run the final checklist | [Quality gate](skills/hot-readme/references/quality-gate.md) |
| Follow a complete example | [Minimal CLI README](skills/hot-readme/examples/minimal-cli.md) |
| Read the full agent instructions | [SKILL.md](skills/hot-readme/SKILL.md) |
| Inspect the mechanical checks | [audit_readme.py](skills/hot-readme/scripts/audit_readme.py) |

## Contributing

Issues and pull requests are welcome in
[Jialiang6/hot-readme](https://github.com/Jialiang6/hot-readme). Keep changes to the
skill rules inside `skills/hot-readme/`, and run the audit script on both README files
before opening a pull request:

```bash
python3 skills/hot-readme/scripts/audit_readme.py README.md
python3 skills/hot-readme/scripts/audit_readme.py README-zh.md
```

## License

MIT License. See [LICENSE](LICENSE) for the full text.
