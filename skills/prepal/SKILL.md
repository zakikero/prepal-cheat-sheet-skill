---
name: prepal
description: "Create or revise a dense exam note sheet, cheat sheet, feuille de notes or aide-mémoire from course material. Use Prepal for editable Word and printable PDF sheets with compact tables, formulas and code."
---

# Prepal Cheat Sheet

Use the dense two-page Word design by default. Maximize useful information on each allowed side, including the last column. Preserve the chosen typography and readable structure. Match the formatting of a requested example while reclaiming unused space unless the student explicitly wants that space reserved.

## Reference and defaults

Read `artifact-template.json`, [the saved preferences](assets/default-preferences.json), and [the layout and content guidance](references/layout-and-content.md). Resolve all paths relative to this skill folder. Inspect the retained DOCX and preview rather than relying on a remembered description of the format.

The retained DOCX is a style reference, not the syllabus for a new course. Keep it byte-for-byte unchanged. Its generic placeholders demonstrate the design; replace them with the current course content, and never treat them as syllabus facts. Do not upload or publish the reference, preview, skill, or course files without a separate request.

## Establish the sheet contract

Start with what the student has. One useful document, a few pasted notes or a partial draft can support a focused sheet. Check the available course materials before asking for more. When important evidence is missing, briefly explain in the student's language which additional files would help most and why. Invite them to share the relevant course folder if convenient. Make this offer once and continue without waiting for optional uploads. If they have nothing else, respect that. With no usable subject content, ask for the smallest useful input, such as a passage from their notes.

Use current exam instructions for allowed resources, scope, exclusions and printed sides. Two double-sided sheets allow four printed pages. When rules are unknown, use the saved layout for a study aid and identify unconfirmed scope or permissions. A partial source supports partial coverage. Preserve spare space when material runs out.

Reuse the saved layout unless the user changes it. For a new sheet, when worked examples or diagrams have not been specified, ask one compact preference question about whether either would be useful; combine it with other necessary questions. Do not inherit these choices from the reference or a previous course. Reuse explicit choices already supplied and do not ask again. Read [preferences](references/preferences.md) for inclusion choices, fallback behavior, and saved defaults. Do not require a questionnaire or raw JSON editing.

## Find practice material and prioritize content

Before selecting or revising content, actively search the available course folders, subfolders and documents for relevant past or mock exams, exercises, worked examples, solutions and marking guides. Follow [the practice review](references/layout-and-content.md#review-exams-and-exercises) even when the student wants no worked examples on the sheet. When the collection permits, reserve fresh questions for the final check before reading their solutions. Use the other materials to identify what students have to do, justify or avoid.

Map the current scope to sources before compressing. Give every required topic useful coverage, including those absent from practice. Use the strongest relevant question patterns, grading criteria and the student's priorities to decide which methods deserve extra space. Apply the same priorities when filling gaps. Record the evidence and any access limits in the companion. If no relevant practice is available, proceed from the course material.

Prioritize usable definitions, distinctions, formulas with conditions and units, calculation procedures, and common mistakes. Add worked examples and diagrams when requested or selected; they are optional content choices, not requirements for every sheet. A formula naming an operation is not necessarily a calculation method: for an unfamiliar inverse, logarithm, recurrence, or transformation, include the steps needed to apply it; add an executable example only when worked examples are selected. Allocate extra space to requested difficulties without silently deleting other required topics. Recalculate numerical examples and flag material source discrepancies outside the page-limited sheet.

## Author and personalize

Use the available Documents skill and its retained-reference workflow, plus the PDF workflow for export verification when available. Copy the reference into the current output workspace; never author over the retained original or the student's existing notes. Adapt the copy's content-bearing paragraphs, tables, equations, and course-specific header/metadata while retaining its design system. Read both pages because the second-page equation and procedure patterns matter too.

Use the measured settings in the layout reference and the selected preferences. Change direct run formatting as well as styles when adjusting typography; changing Normal alone will not change the reference's explicitly formatted text. Recompute table widths when paper geometry or column count changes. Preserve native equations, superscripts, subscripts, accents, and symbols. Keep a complete worked procedure together where practical.

With `content.fill_available_space` enabled, use continuous columns. Keep compact table, heading, subheading and code settings distinct from the body style. Inspect every column after rendering. Follow [the column review procedure](references/layout-and-content.md#use-the-available-page-budget) and use [the PDF checker](scripts/check_columns.py) when available. Reflow, restore useful details from the sources and render again. Review any column ending before the saved 95% threshold, any blank column or page, and large internal gaps. Look for useful additions even above that threshold. Preserve chosen examples and diagram preferences.

If the content does not fit, remove repetition and tighten wording before reducing legibility. Do not silently shrink the selected font, widen the permitted page budget, or omit essential topics. Explain the tradeoff and ask which constraint may change when necessary. Do not fill spare space with unsupported facts or unrelated reference content.

## Review the draft automatically

Before delivery, always perform a [critical review](references/layout-and-content.md#critical-review) using the evidence available. Check the instructor's conventions and whether the sheet actually supports the required tasks. Try representative questions when available, compare with the grading criteria when supplied, fix the most consequential gaps and retest. This review applies even with a single source or when space filling is disabled.

## Verify and deliver

Render the final DOCX and inspect every final page. Check the actual rendered page count, column reading order, tables, equations, clipping, glyphs, header content and avoidable gaps. Respect any reserved space. Export and verify the PDF if supported. If rendering or export is unavailable, label the editable draft as unverified. The retained preview cannot verify pagination of newly written content.

Deliver an editable DOCX and verified print-ready PDF by default, respecting requested formats. Keep preferences, the source and coverage map, priorities, exclusions and the actual review results in a separate Markdown companion. Record the rendered page count, column checks, remaining gaps and anything that could not be verified. Never report complete coverage while required topics remain unresolved.

State the paper size and actual-size/100% print setting, with no extra pages per sheet. The reference's 6.5-point text and narrow margins need a real-size print check; font substitution and printer hardware can affect readability. Suggest testing a few representative exercises with the sheet. Do not book sessions, create check-ins, or modify study progress merely because a sheet was generated.
