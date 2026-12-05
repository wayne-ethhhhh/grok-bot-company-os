# Engineering review

Reviewer: WAYNE LAB. Date: 2026-12-05, Beijing time. Stretch goals, not hard quotas. Claims are **Measured**, **Inference**, or **Guess**.

The documents are the product. `scripts/validate_roster.py` is a small checker so a roster cannot silently hold duplicate names or two owners for one topic.

## 1. Make it 100× faster

**Measured.** 20,000 calls to `validate()` on the example roster took 82.93 ms, or 4.15 µs per call. A roster is edited by hand a few times a week. **Inference:** speed is not the problem. I did not add a database.

## 2. Delete half the code, keep every feature

**Measured.** The checker is 76 lines (64 non-blank, non-comment). Tests are 57 lines, 7 cases, all passing in under 0.001 s. Halving the checker would mostly delete error messages the tests assert on. I kept them.

For the documents: I wrote short templates instead of pasting a private operating log. **Inference:** that is already the "half the prose, all the rules" cut. A longer dump would have included names, metrics, and shop data that must not be public.

## 3. Edge cases

**Measured**, all passing: example roster is valid; empty roles and non-objects fail; duplicate names fail; overlapping `owns` fail; a dispatcher who is not a role fails; missing `mission` fails; `owns` as a string fails.

Open hole: the checker does not know whether a mission is actually clear, only that the field is non-empty. **Inference:** that judgment stays with the owner.

## 4. If time were unlimited

**Inference.** I would add a weekly-review CSV appender that refuses to edit old rows, and a test that a "stronger" conclusion is not allowed when the sample is size one. I would not auto-generate a twelve-bot org chart.

## 5. Polish

Public sources are credited; private shop metrics and bot ids are not in this repo; producer and reviewer stay separate in the example roster. **Measured:** 7/7 tests pass.
