# Quality gate

Run this after drafting and before reporting completion. The audit script checks
mechanics; this rubric checks whether a stranger can understand, try, and trust the
project. Score strictly: a criterion earns its point only when the evidence is in the
file.

## Hard gates (all required, regardless of score)

- No invented facts, numbers, benchmarks, testimonials, compatibility claims, or
  social proof.
- No generated diagram, mock UI, or illustration is presented as a real screenshot,
  benchmark, or user result. Illustrative visuals are labelled as such.
- No visible placeholder text. Missing assets may remain only as
  `<!-- TODO(author): ... -->` comments and must be listed in the final report.
- Every runnable command was executed, or is explicitly reported as unverified.
- Every relative link and image path exists.
- The license name matches the repository; if none exists, it is flagged rather than
  invented.
- `README.md` is in English by default, and `README-zh.md` is a complete Simplified
  Chinese translation linked near the top of both files (unless the user opted out).
- `python3 "${SKILL_DIR:-skills/hot-readme}"/scripts/audit_readme.py README.md`
  and `python3 "${SKILL_DIR:-skills/hot-readme}"/scripts/audit_readme.py README-zh.md`
  both exit with no FAIL.
- Existing valid facts from a prior README are preserved or routed to a destination.

If a hard gate fails, fix it before scoring. Do not trade one gate for a higher score.

## Ten-point rubric

Each item is 0 or 1. There is no partial credit, and “almost” counts as 0.

| # | Criterion | Earn the point when | Score 0 when |
|---:|---|---|---|
| 1 | **Positioning** | The first two sentences name a specific audience, a concrete outcome, and what makes this different. | It only says “a powerful tool” or needs the rest of the README to make sense. |
| 2 | **First screen** | The first 30 lines contain the name, one-sentence value, one primary CTA, a visual or command, no more than four badges, and a deliberate identity device (existing brand asset, real product visual, or original mark/typographic hero) rather than a bare heading. | The CTA is below the first screen, the opening is history/about-us, badges dominate, or the page opens like generic documentation with no visual identity. |
| 3 | **Quick start completeness** | Prerequisites, exact command sequence, expected success signal, and one next step are present on the primary path. | Any of those four is missing, or alternatives crowd the main path. |
| 4 | **Proof** | A real screenshot, GIF, transcript, before/after, or evaluation with method appears before mechanism. | Only adjectives or an unsourced number; a fabricated asset; or no TODO for a missing demo. |
| 5 | **Scanability** | Headings alone outline the project; paragraphs are short; comparisons use tables; TOC exists above ~200 lines. | A feature wall, long unbroken prose, or headings like “Overview” with no information. |
| 6 | **Mechanism** | Three to six concrete steps or concepts explain how the project does its job and what the reader must know to use it. | Architecture dump before usage, unexplained jargon, or no explanation of the core idea. |
| 7 | **Docs routing** | A goal → link map or equivalent sends deep content to existing docs; the README does not duplicate the docs. | No docs links in a large project, broken paths, or the whole manual copied into the README. |
| 8 | **Trust and safety** | Permissions, data flow, security reporting, and known limits are stated for anything that runs code or acts for the user. | The project executes code or acts as an agent and says nothing about access or side effects. |
| 9 | **Truthfulness** | Every number, claim, badge, host, and command can be traced to the repository or a test run; unverified items are marked in the report. | Any invented claim, fake placeholder, untested main-path command presented as tested, or silent gap. |
| 10 | **Community and license** | The exact license is named and linked, and there is a path to contribute (or a TODO if none exists). | No license or wrong license; no contribution path at all. |

## Pass condition

- Total **8/10 or higher**, and
- criteria **1, 3, and 9** must each be 1.

If the score is below 8, or any critical criterion is 0, revise once and re-score.
If it still fails, report the score and the exact missing evidence instead of claiming
the README is complete.

## Final checklist

Copy this list into your working notes for the drafting pass; do not leave it in the
README.

**Facts**
- [ ] I read the manifest, entry points, examples, docs, license, and existing README.
- [ ] Every command came from the repository or a real run; unverified commands are in my report.
- [ ] Every number has a source; every compatibility claim names a tested version.
- [ ] License name matches the repository file.
- [ ] `README.md` is in English by default and `README-zh.md` is a faithful Simplified
      Chinese translation with the same commands, paths, links, and structure.

**First screen**
- [ ] H1 is the project name.
- [ ] The one-sentence value names who it is for and what changes for them.
- [ ] One primary CTA; other links are secondary.
- [ ] Four or fewer badges, all true.
- [ ] The cover has a deliberate identity device from existing brand assets or original
      work derived from the product, not a bare H1 and paragraphs.
- [ ] The H1, promise, and primary action remain live text (or have text equivalents);
      essential copy is not trapped only inside an image.
- [ ] Any visual asset was checked at desktop and mobile widths in light and dark themes;
      no clipped text, and the CTA/code block stayed in the first screen/top third.
- [ ] A real visual or command shows the result; images have alt text and captions.
- [ ] README length is justified; TOC appears only for long files and not above the value proposition.
- [ ] Language links (`[中文](README-zh.md)` and `[English](README.md)`) sit near the top
      of both files and do not displace the primary CTA.

**Quick start**
- [ ] Prerequisites include versions and one relevant platform note.
- [ ] One recommended path; alternatives are collapsed or tabulated.
- [ ] Commands are copy-pasteable with no pseudocode.
- [ ] Expected output or success signal follows the commands.
- [ ] One clear next step is linked.

**Proof and explanation**
- [ ] Proof appears before mechanism.
- [ ] If no proof asset exists, a TODO comment names the exact asset and a concrete example is described.
- [ ] Mechanism is three to six facts a user needs, not internal architecture.
- [ ] Features are written as outcomes, not adjectives.
- [ ] Deep detail is linked in a goal → doc table, not pasted.

**Trust and delivery**
- [ ] Permissions, data handling, security contact, and limitations are present where relevant.
- [ ] FAQ answers real questions; limitations are honest.
- [ ] Contributing and license are present.
- [ ] Numeric claims are dated or linked to method.
- [ ] `audit_readme.py` has no FAIL for `README.md` or `README-zh.md`.
- [ ] The final report lists written files, audit results, commands run, and remaining TODOs.

## Common failures and fixes

| Symptom | Fix |
|---|---|
| Tagline is “A powerful, modern framework” | Name the user, the task, and the outcome; cut every adjective without evidence. |
| Quick start needs a paragraph before it | Move the recommended path to the top; move alternatives into a details block. |
| No screenshot or demo | Use the smallest real transcript or input → output example; leave a TODO for a visual asset. |
| First screen is correct but looks like generic documentation | Build a compact identity block from existing brand assets or an original mark/diagram; keep the live H1 and promise, make one CTA dominant, and keep install in the top third. See `visual-identity.md`. |
| Cover banner pushes the promise and install command down | Shrink or remove the banner; use a compact mark or move the visual later. The CTA must remain visible before scrolling. |
| A generated diagram looks like a real screenshot | Label it as an illustrative diagram in the caption and alt text, keep labels generic, and keep real proof separate. |
| README is a 600-line manual | Build a goal → doc table, move detail to existing docs, keep trust and quick start in place. |
| Feature table has 40 rows | Keep the three to six commands people use; link to full reference. |
| Agent plugin has no safety section | Add what it reads, writes, executes, and sends; list tested hosts and versions. |
| Existing README has unique content that will not fit | Move it to an existing doc, or keep it under a final Reference heading / details block and report it. |
| Claim cannot be verified | Remove it or replace it with a precise TODO comment; do not soften it into vague hype. |
