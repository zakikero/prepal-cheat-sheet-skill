# Can you solve the six questions with the sheet?

[Start with the questions](brief.md) · [Open the one-page sheet](probability.pdf) · [Back to Prepal](../../README.md)

This review covers the fictional [probability brief](brief.md), the only course source for the demo. The first four questions guided the draft. The last two use different numbers and contexts to check whether a reader can apply the methods elsewhere. The brief provides a marking guide for Q1 only.

## What the marking guide changes

**Q1 · Which box did the red counter come from?** The first column pairs a probability tree with expected counts per 100 draws. Each of the three requested steps has a place on the sheet.

| Marking criterion | Where to look in column 1 | Check |
| --- | --- | --- |
| 1 point · Find both joint probabilities | Tree under *Which box did the red counter come from?* | A gives 0.30 × 0.80 = 0.24. B gives 0.70 × 0.20 = 0.14. |
| 1 point · Count every way to see red | *Reverse question* and the Red column of the table | Add the red paths to get 0.38. Dividing by 0.30 would condition on A. |
| 1 point · Calculate and interpret | *Bayes’ rule* and *Interpretation* | 24/38 ≈ 63.2%. A is the more likely source after seeing red. |

## Practice checks

All six questions have a method and the required inputs on the sheet or in the question. The results below were recalculated. There is no instructor answer key for this demo.

| Question | Where to look | Result |
| --- | --- | --- |
| Q2 · Two dice | Column 2, *Two dice, one observed sum* | Of (1,5), (2,4), (3,3), (4,2), (5,1), only two pairs contain a two. The answer is **2/5**. |
| Q3 · Three draws | Column 2, *Sampling without replacement* | Choose two of five reds and one of three blues. There are 30 favorable sets out of 56, giving **15/28**. Replacement would keep the red probability fixed and give 225/512. |
| Q4 · Four flips | Column 3, *Worked game*, then column 4, *Fair price* and *Spread* | Win 6 tokens with probability 3/8 or lose 2 with probability 5/8. Mean profit is **1 token**, standard deviation **√15 ≈ 3.87 tokens**, fair price **3 tokens**. |
| Q5 · Sensor | Column 1, *Reverse question* and *Total probability* | Per 100 tiles, expect 12 flashes from blue tiles and 4 from white. Among all flashes the blue share is **12/16 = 75%**. |
| Q6 · Spinner | Column 3, *Geometric waiting time* | First success on spin four requires three failures then a success, **0.8³ × 0.2 = 10.24%**. At least one success by spin four allows earlier successes, **1 − 0.8⁴ = 59.04%**. |

## Coverage and layout

The five required topics appear in order. Conditional probability gets the opening diagram because Q1 has an explicit marking guide. Events span columns 1–2, counting and sampling use column 2, discrete models span columns 2–3, and expected value and risk span columns 3–4. The current brief excludes continuous distributions.

The first draft left room in columns 1 and 4. The revision added a comparison of four events using the same box data, a second variance calculation, repeated plays and a cumulative probability table.

| Final PDF · one Letter page | Column 1 | Column 2 | Column 3 | Column 4 |
| --- | ---: | ---: | ---: | ---: |
| Last content as a share of usable height | 97.0% | 98.7% | 98.5% | 96.4% |

The [column checker](../../skills/prepal/scripts/check_columns.py) measures where content ends. These percentages describe the layout only. The Word export was visually checked for column flow, equations, diagrams and table boundaries. Print at actual size to check the 6.5 pt text on your own printer.
