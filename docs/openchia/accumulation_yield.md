# Accumulation yield estimator

`function_library/yield_estimators/accumulation.py` is the library's estimator
for an open search: work whose credit has no declared limit. It is an unchanged
copy of `credit_assignment/accumulation.py` from `chian/episode_workflow`
(SHA-256 `71e29778cbe46b27794c9b1dcdc7aa0091683790f090b864674795409d0159bb`;
the file was not yet committed in its repository when it was copied, so the
hash, not a revision, identifies it). GPAL holds its own copy in
`gpal/episodic_workflow/episode_support/accumulation.py`, with the same hash.

A built Episode does not usually call it directly. The ready stop rule
`open_search` in `function_library/yield_estimators/stop_rules.py` is made of
it, and an Episode binds that rule in a few lines of its own
`yield_estimator.py`, from its own copy in `support/` (see "The yield
estimator" in [`episode_folder.md`](episode_folder.md)).

## What it estimates

`accumulation_yield(score_history, *, initial_expectation, max_score,
score_resolution, outstanding_history)` reads the whole record: a starting
score, then the score held after each observation. It fits one curve to all of
it and reads from that curve the credit the next observation is expected to
gain. There is no window, and no observation is classed as productive or dry:
the fit uses how much credit was gained over how much exposure.

```text
gained            = score now - starting score
exposure          = observations + 1
yield_expectation = (initial_expectation + gained) / exposure
```

`initial_expectation` is the yield expectation before the first observation,
in credit per observation. It is the starting value of that one number, not a
multiplier on it: every observation moves it, a gain up by its size and an
observation without gain down. A record that never gains reads
`initial_expectation / (observations + 1)`. When it is not given it is
`max_score`; an Episode with neither must state it.

The estimator says to stop when, after at least one observation,
`yield_expectation` is below `score_resolution`, the smallest credit that
counts (`saturated`), and at once when the score has reached `max_score`
(`complete`).

### Weighing outstanding credit

When the credit still on offer is known (`outstanding_history`, one value per
score), each observation is taken to find each outstanding credit at one rate,
and the fitted curve is the saturating curve that rate draws against what is on
offer:

```text
exposure          = outstanding at the start + outstanding before each observation
yield_rate        = (initial_expectation + gained) / exposure
yield_expectation = outstanding now * yield_rate
```

The same stop applies, and it is `complete` at once when the outstanding
credit is below `score_resolution`.

### Withdrawn credit

A score may fall. `accumulation_curve` gives the curve to fit: the most credit
held so far. Credit earned back is not a new gain, and the observations it took
are still exposure. A record `0, 1, 2, 3, 4, 1, 2, 3, 4` is fitted as
`0, 1, 2, 3, 4, 4, 4, 4, 4`: gained 4 over an exposure of 9.

### What it returns

`AccumulationYieldReport` carries `should_yield`, `outcome`, `score`,
`max_score`, `observations`, `gained`, `exposure`, `yield_rate`,
`yield_expectation`, `stop_below`, `score_resolution`, `initial_expectation`
and `outstanding`; `as_record()` gives them as a dict.

## The ready rule made of it: `open_search`

`open_search(initial_expectation=1.0, score_resolution=0.035)` turns the
formula into a folder's `FORMULA`, `SETTINGS`, `fit` and `should_stop`. Its
observations are the goes whose outcome does not say `nothing_done`; a go on
which nothing could happen is left out of the fit entirely. Each observation
counts for the real time it took, against the typical go's (the median), so a
long go that adds nothing weighs as the typical goes its time would have held.
With every go the same length it expects exactly what `accumulation_yield`
expects. Its `FORMULA` text in `stop_rules.py` states this in full.

How long such an Episode runs is set by these two settings: with nothing
gained it ends once the time spent passes about
`initial_expectation / score_resolution - 1` typical goes. A folder's
`yield_estimator_settings.json` may replace them.

## Checks

```bash
scripts/run_tests.sh \
  tests/function_library/yield_estimators/test_accumulation_yield.py \
  tests/function_library/yield_estimators/test_stop_rules.py
```
