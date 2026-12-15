# Reference layout and exam usefulness

## Measured design authority

The retained `assets/reference.docx` is a neutral redistribution copy of the approved Prepal design, with generic content slots rather than private course notes. Its SHA-256 is `36549ec26e6281ba18e5dd120cf0034ec4183acc1131c72bea17c0d8619e0e2c`. Re-inspect if the retained reference ever changes; do not overwrite it to make a hash check pass.

| Component | Reference value |
| --- | --- |
| Paper | Letter, portrait, 12240 x 15840 twips (8.5 x 11 inches) |
| Pages | Two rendered pages, four columns per page |
| Margins | Top 380 twips; left/right/bottom 300 twips |
| Header/footer distances | 140 / 150 twips |
| Columns | Four equal widths, 150-twip gaps, vertical separators |
| Usable column width | Approximately 2797.5 twips at the reference geometry |
| Body | Calibri, 6.5 points, black, justified |
| Main headings | Numbered Calibri bold 8.5 pt, blue `1F4E78`, 2 pt before |
| Subheadings | Calibri bold 7 pt, black, 1 pt before. Keep both heading levels with following text. |
| Paragraphs | Word multiple 0.75 (180/240). Zero after and zero before except headings. Use bold lead-ins and a 90-twip hanging indent for bullets. |
| Tables | Fixed 2740 twips at default geometry. Left-aligned Calibri 6 pt, multiple 170/240. Zero paragraph spacing. Keep each row intact and headers with the next row. |
| Cells | 30 twips left/right, zero top/bottom. Single 0.25 pt `888888` borders. Bold first row on `DDEBF7`. Follow each table with a 3 pt exact spacer paragraph. |
| Code | Consolas 6 pt inline. Blocks use Consolas 5.5 pt on `F2F2F2`, left aligned, 0.75 spacing. Preserve indentation. |
| Header | Short course label, right-aligned italic Calibri 5.5 pt, `666666`, exact 8 pt line. No cover. |
| Mathematics | Editable Word equations in Cambria Math. The model contains 32 neutral examples. |
| Flow | One section with continuous automatic column flow. Avoid manual page or column breaks by default. |

Apply these settings to each relevant text run and paragraph. The named Word styles alone do not control the appearance. For a changed paper size or column geometry, scale the table to at most the new column width, preserving the default table-to-column ratio (2740/2797.5). Choose internal widths according to the data.

Inspect both pages. The generic slots repeat to demonstrate density. Replace or remove all of them, including sample formulas, code and header text. Choose topics, table count and space per topic from the actual sources. Keep course details out of reusable assets.

## Coverage before compression

Create a compact companion map with columns such as topic, source/page, exam status, sheet location, and coverage (`covered`, `partial`, `missing`, `excluded`, `unresolved`). Use PDF-viewer page numbers or actual slide numbers consistently. An exam-specific course section and explicit teacher exclusions outrank a random older exam.

Check every required chapter, including conceptual subsections that have no exercise in the practice set. A chapter heading alone is not coverage: note which concepts or methods are actually summarized. Do not inherit omissions in this reference as proof that the omitted topic is never examinable.

For a new subject, use its current sources. The reference's placeholder text is layout scaffolding, not syllabus content. Replace it with the new course material.

## Keep the sheet executable

- A definition should distinguish a concept from its common near-neighbor.
- A formula should identify symbols, units, prerequisites, and the intended result.
- A calculation procedure should show input, transformations, result, and a quick check. Inverse notation alone does not explain how to compute an inverse.
- When worked examples are selected, use independently checked numbers and make the decisive step visible, rather than just state a numerical answer.
- A comparison table should help choose the correct method, not replace necessary reasoning with isolated labels.
- An error reminder should point to an actual mathematical or conceptual trap, not predict exam questions.

For instance, "find the inverse modulo the specified modulus; verify the product leaves remainder one" is more usable than a bare inverse symbol for a student who asked for calculation support. Apply that lesson to the new subject without adding unrelated subject matter.

## Use the available page budget

When `content.fill_available_space` is true, maximize the amount of distinct, useful information at the selected sizes. A sample controls the visual style. Reclaim its empty space unless the student asks for reserved space. Use the whole allowed page budget, including the last column. Do not impose equal topic lengths, fixed word counts or a section per column.

1. Render the draft. Check the actual page count and inspect all columns in reading order. With pypdfium2 and Pillow, run `python scripts/check_columns.py sheet.pdf` from the skill folder. Pass `--preferences applied.json` with a full task-local copy of the effective preferences if layout or page count changed. Otherwise perform the same check visually.
2. The checker measures the last visible mark from the top of the usable column and the largest blank band inside it. It excludes margins and column separators. Review every empty or missing column, any ending below 95% and any top or interior gap greater than 5% of usable height at the default threshold. These are review signals. A low horizontal line or a diagram can distort the measure. Check visually even when the numbers pass.
3. Clear unnecessary breaks, blank paragraphs and long keep-with-next chains. Keep headings with a first line and table rows intact. Allow long tables to flow between rows, repeating headers as needed. Move short related entries into gaps without breaking reading order or splitting a calculation that needs to stay together.
4. Revisit the source map. Recover missing required concepts first, then conditions, notation, steps, contrasts, exceptions and errors. Fit short useful reminders into smaller spaces. Include worked examples or diagrams only when selected. Verify all additions and refresh the companion.
5. Render and check again after each change. Continue while a useful addition fits or reflow improves coverage. Stop when no useful improvement fits the constraints. Document unavoidable gaps in the companion. Never pad, duplicate, invent facts, shrink the selected fonts, inflate spacing or add pages to hit a number.

## Fit and final checks

Remove duplicates first. Then shorten prose, combine nearby definitions, and replace repeated statements with a comparison. Do not remove conditions that make a formula valid. If a required concept remains uncovered, disclose it before calling the sheet comprehensive.

When changing paper size, orientation, margins, or column count, derive table widths from the new usable column width. Do not reuse a hard-coded full-page table width. Avoid equations or indivisible tokens wider than the column. Verify column breaks and the order in which a reader encounters tables and examples.

Render every page and check actual page count. A filename saying "2 pages", a Word metadata count, or the retained preview is not sufficient. Inspect at both reading zoom and real print size. Keep superscripts, subscripts, accents, tables, and section headings intact. If PDF export uses a different renderer, verify that PDF too.

Small type and narrow margins are an explicit style choice here, not a general recommendation for all students or printers. State Letter/A4/etc. and 100%/actual-size printing; avoid "fit multiple pages per sheet". Encourage a test print, and offer a less-dense variant if the student cannot comfortably read the result.
