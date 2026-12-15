[![Prepal for Codex. A close-up of the probability sheet with a worked probability tree and a dice grid.](docs/prepal.png)](examples/probability/probability.pdf)

<p align="center">
  <a href="README.fr.md"><strong>Français</strong></a> &nbsp; · &nbsp;
  <a href="#quick-start">Quick start</a> &nbsp; · &nbsp;
  <a href="examples/probability/probability.pdf">View PDF</a> &nbsp; · &nbsp;
  <a href="https://github.com/zakikero/prepal-cheat-sheet-skill/raw/refs/heads/main/examples/probability/probability.docx">Download Word</a>
</p>

**Prepal** is a Codex skill that turns notes, slides and past exams into an editable Word cheat sheet and a printable PDF. Give it your page limit and the materials you have. A separate review shows which questions you can solve with the sheet and where the gaps are.

## One page, six questions

A machine picks box A 30% of the time and box B otherwise. Red counters make up 80% of A and 20% of B. **If you draw a red counter, how likely is it that it came from A?**

The marking guide awards a point for counting *both* ways to draw red. The first column shows a tree and a table. In 100 draws, expect 24 red counters from A and 14 from B. That gives **24 out of 38, or about 63%**. The sheet also shows why dividing by 30 answers a different question.

| Explore the probability demo | What to look for |
| --- | --- |
| [Course notes and practice questions](examples/probability/brief.md) | Five topics, a three-point marking guide and a one-page limit. |
| [Printable PDF](examples/probability/probability.pdf) · [Editable Word file](https://github.com/zakikero/prepal-cheat-sheet-skill/raw/refs/heads/main/examples/probability/probability.docx) | Four columns with native Word equations, ten tables and three diagrams. |
| [Review and answer checks](examples/probability/review.md) | Try questions 5 and 6 first. Then see which entries let you solve them. |

<details>
<summary><strong>Preview the full page here</strong></summary>

[![Full probability sheet with four columns covering conditional probability, events, sampling, discrete models and expected value.](examples/probability/preview.png)](examples/probability/probability.pdf)

</details>

The demo uses a fictional course written for this repository. You can try it without sharing any personal notes.

## Quick start

**1. Install the skill.** Paste this into Codex.

```text
Use $skill-installer to install this skill. Preserve my existing preferences.
https://github.com/zakikero/prepal-cheat-sheet-skill/tree/main/skills/prepal
```

**2. Make a sheet.** Attach [the demo brief](examples/probability/brief.md) or your own notes, or point Codex to a course folder. Start a new turn and try this prompt.

```text
$prepal Make a one-page sheet in English from the attached material.
Use four columns. Include worked examples and diagrams.
Check the draft against the practice questions and give me the Word file,
a printable PDF and a separate review.
```

## What gets the space?

- **Start with one document.** Even pasted notes work. Prepal identifies what extra material would help and keeps going with what it has.
- **Follow the current exam rules.** Prepal searches the course files you share for exercises, past exams, solutions and marking guides. Recurring tasks and graded steps get more room. Required topics stay in scope even if no exercise covers them.
- **Try the sheet on actual questions.** When there are enough questions, Prepal sets some aside, tests the draft, fixes missing steps and tries again. With notes alone, it checks the draft against those notes and explains what it couldn't test.
- **Review every column.** A column ending before 95% of its usable height triggers a second look. Prepal checks gaps and restores useful detail where it fits. It keeps the chosen font size and leaves space free when the sources run out.

## Make it yours

The [default layout](skills/prepal/assets/default-preferences.json) uses Canadian French, two printed Letter pages, four columns per page and 6.5 pt Calibri. Ask for a different language, page count, font size or emphasis. Prepal asks about worked examples and diagrams unless you've already chosen. Changes apply to one sheet unless you ask to save them.

```text
$prepal Use three columns and 8 pt text this time. Focus on picking the
right formula. Include diagrams and skip worked examples.
```

Check your instructor’s rules before taking a sheet into an exam. Test-print at **100% scale, one page per side** to check the small type and narrow margins.

<details>
<summary><strong>Installation, upgrades and the older study planner</strong></summary>

Install only [skills/prepal](skills/prepal). The installer normally uses `$CODEX_HOME/skills` or `~/.codex/skills` and stops if the directory exists. If the skill doesn't appear in a new turn, restart Codex.

If the old planner occupies the `prepal` directory, move it to `exam-prep` before installing. Use `$exam-prep` for study planning and `$prepal` for sheets. Back up local edits and saved preferences, including those from `artifact-template-prepal-cheat-sheet`, before updating. Keep one active copy per skill.

For a manual install, use these arguments with [Skill Installer](https://learn.chatgpt.com/docs/build-skills).

```text
--repo zakikero/prepal-cheat-sheet-skill --path skills/prepal --ref main --method git
```

</details>

<details>
<summary><strong>Rendering, fonts and the PDF checker</strong></summary>

Use a Codex environment with document creation and PDF rendering tools. The [Word template](skills/prepal/assets/reference.docx) uses neutral placeholder text. Calibri, Cambria Math and Consolas give the closest match. If fonts change, render again. If rendering is unavailable, Prepal labels the Word draft as unverified.

From `skills/prepal`, with `pypdfium2` and `Pillow` installed, run the [column checker](skills/prepal/scripts/check_columns.py). Pass `--preferences applied.json` for a custom layout.

```sh
python scripts/check_columns.py sheet.pdf
```

The report measures column endings and blank bands. Inspect the pages for legibility, clipping and missing content as well.

</details>

[Skill instructions](skills/prepal/SKILL.md) · [Content and layout](skills/prepal/references/layout-and-content.md) · [Critical review](skills/prepal/references/layout-and-content.md#critical-review) · [Preferences](skills/prepal/references/preferences.md)
