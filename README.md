# Prepal Cheat Sheet

Use `$prepal` for dense, editable exam sheets grounded in course materials. The study planner is a separate skill called `$exam-prep`.

The default layout is **two printed Letter pages, four columns per page**, with blue headings, Calibri 6.5-point body text, native Word equations, and compact tables. Language, page count, typography, and emphasis can be changed per request.

Text flows continuously through the columns. The default uses 7 pt subheadings, 6 pt table cells and 5.5 pt code blocks. Prepal checks all eight columns after rendering, revisits noticeable gaps and adds useful material from the selected sources. A column ending before 95% of its usable height triggers review. Worked examples and diagrams remain optional.

If the old planner occupies the `prepal` folder, migrate it to Exam Prep before installing this skill. Preserve local edits and any preferences from the earlier `artifact-template-prepal-cheat-sheet` package. Keep only one active copy of each skill.

## Install by asking your agent

Give this command to Codex:

```text
Use $skill-installer to install https://github.com/zakikero/prepal-cheat-sheet-skill/tree/main/skills/prepal. Use my existing GitHub access. If a valid installation already exists, preserve it and my saved preferences rather than overwriting it.
```

This repository is public. Install only the reusable skill directory. Keep personal course files and saved preferences local.

The agent should locate its built-in Skill Installer and use the available Python runtime. Its equivalent installer arguments are:

```text
--repo zakikero/prepal-cheat-sheet-skill --path skills/prepal --ref main --method git
```

The built-in installer copies the entire skill directory, including the reference and preferences. Its default destination is under `$CODEX_HOME/skills`, or `~/.codex/skills` when `CODEX_HOME` is unset. Let your agent resolve the paths for your installation. The installer stops if the destination already exists; it does not automatically update an existing skill.

## What to share

Start with one useful document or paste the notes you have. You can also share a course folder. Prepal suggests the most useful missing sources and continues with what is available.

| If you have… | How Prepal uses it |
| --- | --- |
| Exam instructions | Confirms chapters, exclusions and permitted pages. |
| Notes or slides | Checks concepts, notation, formulas and methods. |
| Exercises or past exams | Identifies recurring tasks and tests the draft on actual questions. |
| Corrections or marking guides | Checks which steps, justifications and answer formats earn credit. |

## Use it

On your next turn, attach your course files or provide their folder and ask:

```text
Use $prepal to create a two-page study sheet from these files. Include the relevant formulas with brief explanations of how to use them. Fill the available space with useful material and ask whether worked examples or diagrams would help if I have not specified them. Deliver an editable DOCX, a verified PDF, and a separate coverage companion.
```

To install and start a sheet in the same request:

```text
Use $skill-installer to install https://github.com/zakikero/prepal-cheat-sheet-skill/tree/main/skills/prepal, preserving any valid existing installation and saved preferences. Then read the installed SKILL.md directly and follow it to create a two-page study sheet from my attached course files. Ask about examples and diagrams if unspecified.
```

New skills are normally detected automatically. If the skill is not visible, start a new turn or restart Codex. Reading the installed `SKILL.md` directly lets the agent follow it during the installation turn without assuming the skill list has already refreshed.

## What it does

- Maps the supplied course material before compressing it.
- Includes required topics even when they have no practice exercise.
- Keeps formulas usable with definitions, conditions, units, and application steps.
- Searches the available course folders and documents for [past exams, exercises, worked examples and grading guides](skills/prepal/references/layout-and-content.md#review-exams-and-exercises).
- Uses recurring question types and marking criteria to prioritize methods, checks and pitfalls. Records the supporting questions and any gaps in the companion.
- Runs a [critical review](skills/prepal/references/layout-and-content.md#critical-review) before delivery. When enough material exists, Prepal saves fresh questions to test the draft, repairs gaps and retries the affected tasks. With notes alone it checks those sources and states the limits of the review.
- Revisits avoidable blank areas after rendering and adds useful source-supported information.
- Preserves the chosen page limit, geometry, font size, and legibility.
- Checks every rendered page, equations, tables, and column boundaries.
- Keeps scope, source discrepancies, exclusions, and unresolved gaps in a separate companion.

Prepal reviews practice material even when you leave solved examples off the sheet. Current exam instructions and exclusions take precedence over older material. If no relevant exercises are available, Prepal still builds the sheet from the course sources. Worked examples and diagrams remain separate preferences.

## Defaults and customization

The defaults are stored in [default-preferences.json](skills/prepal/assets/default-preferences.json). They include French Canadian, two pages, relevant use of available space, and `"ask"` for worked examples and diagrams.

For example:

```text
Use $prepal, but make this one English, with three columns and no worked examples.
```

A one-off request changes that sheet. Ask explicitly to remember a choice if you want the agent to update your local defaults. Keep existing local preferences when downloading a new version.

## Reference and dependencies

The retained [reference.docx](skills/prepal/assets/reference.docx) and preview contain **neutral layout placeholders**, not private course notes. They demonstrate the design; they are not content to reuse as a syllabus.

This repository does not include course uploads, completed student sheets, private workspace files, credentials, or document rendering runtimes.

Use a Codex environment with document creation and PDF rendering tools. The skill uses the Documents and PDF workflows when available. Calibri, Consolas and Cambria Math should be available for the closest match; font substitution requires a fresh render and layout check. If rendering is unavailable, the agent must label the editable document as an unverified draft.

## Checking a rendered PDF

From `skills/prepal`, run `python scripts/check_columns.py sheet.pdf` with pypdfium2 and Pillow. Pass `--preferences applied.json` for a different layout. The script reports column endings and blank bands locally. Check the actual pages for legibility, missing material and overflow as well. See [column review](skills/prepal/references/layout-and-content.md#use-the-available-page-budget).

## Package

```text
skills/prepal/
  SKILL.md
  artifact-template.json
  agents/openai.yaml
  assets/default-preferences.json
  assets/reference.docx
  assets/preview.png
  references/layout-and-content.md
  references/preferences.md
  scripts/check_columns.py
```

## Documentation

- [OpenAI documentation on skills and Skill Installer](https://learn.chatgpt.com/docs/build-skills)
- [Skill instructions](skills/prepal/SKILL.md)
- [Layout and content guidance](skills/prepal/references/layout-and-content.md)
