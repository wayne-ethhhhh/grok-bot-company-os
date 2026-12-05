# Weekly review routine (template)

Trigger (Beijing time): Sunday 21:00.

    0 21 * * 0

## Intent

Once a week, look at a small set of metrics for each bot and decide whether it got stronger, stayed flat, got weaker, cannot be judged, or the metric does not apply. Do not invent numbers. If you cannot measure something, write "not measured".

Before you treat a number as a conclusion, list what else it might be measuring (missed logs, duplicates, a sample that is too small, ordinary noise, the owner being away, usage limits stopping a run). If the noise is larger than the effect, do not conclude.

A change in process counts as "it worked" only if the metric improves for two weeks in a row, or if you re-ran the comparison. One good week is not enough.

## Suggested metrics (edit to fit)

For every bot, pick two metrics you can actually observe:

- Owner correction count: times the owner had to overturn a fact, a number, or a method. Clarifying questions and taste changes do not count. Lower is better.
- Redo count: times the same delivery was sent back for quality, not because the owner changed the brief. Lower is better.

Add one job-specific metric only when you have a real data source (for example, first-pass rate on a video QA script, or draft cards the owner actually posted). Do not fill this with guesses.

## How to record

Append a row. Do not edit old rows. If you made a mistake, add a new row that says "correction: …".

| Week (Mon–Sun, Beijing time) | Bot | Metric | This week | vs last week | What else it might measure | Conclusion | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |

Conclusions: stronger / unchanged / weaker / cannot tell / not applicable.

## Destination

Send the table to the owner in this chat. If a bot had no work this week, write "not applicable" rather than "weaker".
