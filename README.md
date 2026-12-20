# hot-readme

Write READMEs that turn a curious visitor into a user, without inventing claims or
burying the first step.

`hot-readme` is an AI skill for writing, rewriting, and auditing project READMEs. It
handles CLI tools, libraries, apps, agent plugins and skills, frameworks, and models.
It is plain Markdown instructions plus one Python script, so it works with any agent
that can read a `SKILL.md`, with or without a dedicated skills directory.

## Install

Set `SKILLS_DIR` to the skills directory your agent reads and copy the folder into it,
or give your agent [`SKILL.md`](skills/hot-readme/SKILL.md) along with its
`references/` folder directly. Nothing else needs to be installed.

```bash
cp -r skills/hot-readme "$SKILLS_DIR"/
```

Confirm the offline audit tool is available:

```bash
python3 skills/hot-readme/scripts/audit_readme.py --help
```

## Use it

Ask your agent to write or improve a README in a repository:

```text
Write a README for this project. Use the hot-readme skill.
```

Or ask for an audit of the current file:

```text
Audit README.md with hot-readme and fix every failure.
```

You can also run the mechanical checks yourself:

```bash
python3 skills/hot-readme/scripts/audit_readme.py README.md
python3 skills/hot-readme/scripts/audit_readme.py README.md --json
```

The script exits `0` when there are no failures, `1` when there are failures, and `2`
for a missing file. It never accesses the network and never runs project commands.

## What it fixes

Most READMEs answer "what features does this have?" when a visitor is asking four
other questions: what is this, should I care, how do I try it, and why should I trust
it? The skill rewrites the page around those questions.

- Leads with a concrete outcome for a specific audience, not a mission statement.
- Puts one tested path to a first success near the top.
- Shows a real result before explaining the mechanism.
- Routes deep material to documentation instead of pasting a manual.
- States permissions, limits, and license for anything that executes code.
- Adds missing proof as an author-only comment rather than inventing a number.

A README cannot make a weak product popular. It can make a good product easy to
understand, try, trust, and share. That is what this skill optimizes.

## How it works

The skill follows the same process every time, with two execution paths:

1. **Build a fact sheet.** Read manifests, entry points, examples, docs, license,
   screenshots, and any existing README. Only verifiable facts may enter the draft.
2. **Classify the project.** Choose one of six archetypes and a maturity level. The
   archetype decides the section order and length target, not a universal template.
3. **Draft the page.** Write the hero, tested quick start, proof, explanation, docs
   map, and trust blocks using the rules in the references.
4. **Verify and audit.** Run every command that can run, check every relative path,
   and pass the mechanical audit.
5. **Score and revise.** A ten-point rubric gates completion. A low score forces a
   revision; missing evidence is reported, not hidden.

Models that can reliably apply the references get the full playbook. Smaller models,
or any model working in a hurry, can use the complete Lite Path inside `SKILL.md`: a
fixed skeleton, explicit fallback rules, and the same hard gates. The quality line
does not move by model.

## Quality gates

Every output is checked against these conditions:

- No invented numbers, benchmarks, testimonials, or compatibility claims.
- No unfilled template text visible to readers; missing assets use an author-only
  comment and appear in the final report.
- One recommended path to a first success, with prerequisites and an expected result.
- The first code block appears in the top third of the README.
- Four or fewer badges, all backed by real sources.
- Every relative link and image path exists.
- The audit script reports zero failures.
- A ten-point review scores at least eight, with positioning, quick start, and
  truthfulness mandatory.

## Documentation

| I want to... | Read... |
|---|---|
| Understand the research behind the rules | [Case study of seven READMEs](skills/hot-readme/references/case-study.md) |
| Choose a structure for my project type | [Archetypes](skills/hot-readme/references/archetypes.md) |
| See section-by-section writing patterns | [Playbook](skills/hot-readme/references/playbook.md) |
| Score a README and run the final checklist | [Quality gate](skills/hot-readme/references/quality-gate.md) |
| Follow a complete example | [Minimal CLI README](skills/hot-readme/examples/minimal-cli.md) |
| Read the full agent instructions | [SKILL.md](skills/hot-readme/SKILL.md) |
| Inspect the mechanical checks | [audit_readme.py](skills/hot-readme/scripts/audit_readme.py) |

## Limits

The audit script checks mechanics, not meaning. It cannot tell whether a claim is
true, whether a screenshot is current, or whether the chosen structure suits the
audience. Those decisions stay with the agent and the author, using the rubric and
the repository's own facts.

The skill does not generate screenshots, benchmarks, or social proof. When the
repository has none, it marks the gap and describes the smallest real example.

## License

MIT License. See [LICENSE](LICENSE) for the full text.

You may use, copy, modify, merge, publish, distribute, sublicense, and sell copies of
this project, provided the copyright notice and this permission notice are included
in all copies. The software is provided as-is, without warranty of any kind.
