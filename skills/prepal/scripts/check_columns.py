"""Report vertical gaps in each rendered column of a Prepal PDF.

Usage: python scripts/check_columns.py sheet.pdf [--preferences applied.json]
Dependencies: pypdfium2 and Pillow. Reads the PDF locally, writes JSON to stdout.
"""
import argparse
from itertools import groupby
import json
from pathlib import Path


def measure(ink_rows, target):
    """Count blank bands, excluding normal interline space. All units are percentages."""
    n = len(ink_rows)
    marks = [i for i, ink in enumerate(ink_rows) if ink]
    if not marks:
        return dict(end_pct=0, top_gap_pct=0, inner_gap_pct=0, review=True, empty=True)
    start, stop = marks[0], marks[-1] + 1
    internal = max((sum(1 for _ in rows) for ink, rows in
                    groupby(ink_rows[start:stop]) if not ink), default=0)
    end_pct = 100 * stop / n
    top_pct = 100 * start / n
    inner_pct = 100 * internal / n
    return dict(end_pct=round(end_pct, 1), top_gap_pct=round(top_pct, 1),
                inner_gap_pct=round(inner_pct, 1), empty=False,
                review=end_pct < target or max(top_pct, inner_pct) > 100 - target)


def page_columns(image, size_pt, layout, target):
    """Use actual PDF page dimensions and the applied Word section geometry."""
    margins = layout["margins_twips"]
    width, height = (pt * 20 for pt in size_pt)
    count = layout["columns"]
    gap = layout["column_gap_twips"]
    span = width - margins["left"] - margins["right"] - (count - 1) * gap
    if count < 1 or gap < 0 or span <= 0 or min(margins.values()) < 0:
        raise ValueError("Invalid column geometry")
    dy = image.height / height
    dx = image.width / width
    y0 = round(margins["top"] * dy)
    y1 = round((height - margins["bottom"]) * dy)
    if y1 <= y0:
        raise ValueError("No printable height")
    # Ignore light fills, minor raster noise, vertical rules and the page header.
    ink = image.convert("L").point([int(value < 190) for value in range(256)])
    for i in range(count):
        start = margins["left"] + i * (span / count + gap)
        x0 = round(start * dx) + 2
        x1 = round((start + span / count) * dx) - 2
        if x1 <= x0:
            raise ValueError("Column too narrow")
        col = ink.crop((x0, y0, x1, y1))
        data = col.tobytes()
        rows = [sum(data[j:j+col.width]) >= 4 for j in range(0, len(data), col.width)]
        yield {"column": i + 1, **measure(rows, target)}


def audit(pdf, prefs):
    import pypdfium2 as pdfium
    target = prefs["content"].get("column_review_threshold_percent", 95)
    if not 0 < target <= 100:
        raise ValueError("Review threshold must be in (0, 100]")
    pages = []
    with pdfium.PdfDocument(pdf) as doc:
        for number, page in enumerate(doc, start=1):
            bitmap = page.render(scale=3)
            cols = list(page_columns(bitmap.to_pil(), page.get_size(), prefs["layout"], target))
            pages.append({"page": number, "columns": cols})
            bitmap.close()
            page.close()
    return {"expected_pages": prefs["printed_pages"], "actual_pages": len(pages),
            "page_count_matches": len(pages) == prefs["printed_pages"],
            "review_threshold_pct": target, "pages": pages}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--preferences", type=Path, default=(
        Path(__file__).resolve().parents[1] / "assets" / "default-preferences.json"))
    args = parser.parse_args()
    try:
        settings = json.loads(args.preferences.read_text(encoding="utf-8-sig"))
        print(json.dumps(audit(args.pdf, settings), indent=2))
    except ImportError:
        parser.error("Use pypdfium2 and Pillow or inspect each rendered column visually.")
