# Accumulation yield estimator

`numeric_control_library/accumulation.py` is an unchanged copy of
`credit_assignment/accumulation.py` from `chian/episode_workflow` (SHA-256
`71e29778cbe46b27794c9b1dcdc7aa0091683790f090b864674795409d0159bb`).
That file was not yet committed in its repository when it was copied, so the
hash, not a revision, identifies it.
`numeric_control_library/accumulation_control.py` registers it and binds it to
the existing `Grain.controller` boundary.

The existing Chao2 estimator, its composition and approved Architecture
bindings are unchanged. This estimator needs the order of observations, which
cannot be recovered from anonymous incidence counts, so it is a separate
selection with its own observation type.

## What it estimates

The input is an ordered score record: a starting score, then the score held
after each completed unit (one observation each). The estimator fits one curve
to the whole record and reads from it the credit the next observation is
expected to gain. There is no window, and no observation is classified as
productive or dry: what the fit uses is how much credit was gained and over how
much exposure.

```text
gained            = score now - starting score
exposure          = observations + 1
yield_rate        = (initial_expectation + gained) / exposure
yield_expectation = yield_rate
```

`initial_expectation` is the yield expectation before the first observation,
in credit per observation. It is the starting value of that one number, not a
multiplier on it: every observation moves it, a gain up by its size and an
observation without gain down. A record that never gains reads
`initial_expectation / (observations + 1)`. It has no default here: every
binding states it.

The Episode stops when, after at least one observation, `yield_expectation` is
below `score_resolution`, the smallest credit that counts (`saturated`). It
also stops at once when the score has reached `max_score` (`complete`).

### Weighing outstanding credit

With `weigh_outstanding`, and once an observation has stated the credit the
goal still offers, each observation is taken to find each outstanding credit at
one rate. The fitted curve is then the saturating curve that rate draws against
what is on offer:

```text
exposure          = outstanding at the start + outstanding before each observation
yield_rate        = (initial_expectation + gained) / exposure
yield_expectation = outstanding now * yield_rate
```

Before any observation this is again `initial_expectation`. The same stop rule
applies, and the Episode stops at once (`complete`) when the outstanding credit
is below `score_resolution`.

The estimator takes the outstanding credit at every point of the record, one
value per score. The controller keeps that history. Until an observation states
outstanding credit the unweighted form is used; from then on the points before
it take the first stated value.

### Withdrawn credit

A record's score may fall. `accumulation_curve` gives the curve that is fitted:
the most credit held so far. Credit earned back is not a new gain, and the
observations it took are still exposure. A record such as
`0, 1, 2, 3, 4, 1, 2, 3, 4` is fitted as `0, 1, 2, 3, 4, 4, 4, 4, 4`: gained 4
over an exposure of 9, with no stop caused by the recovery itself.

### Report

`AccumulationYieldReport` carries `should_yield`, `outcome`, `score`,
`max_score`, `observations`, `gained`, `exposure`, `yield_rate`,
`yield_expectation`, `stop_below`, `score_resolution`, `initial_expectation`
and `outstanding`.

## Selecting it

```python
from numeric_control_library import (
    AccumulationObservation,
    compose_accumulation_controller,
)

factory = compose_accumulation_controller(
    epoch="task",
    parameters={
        "score_resolution": 0.025,
        "initial_expectation": 7.5,
        "weigh_outstanding": True,
    },
)
grain = Grain("assessment", "one evidence acquisition", "credited findings", factory)
```

| Parameter | Required | Meaning |
| --- | --- | --- |
| `score_resolution` | yes | The smallest credit that counts; the expectation below which the Episode stops. |
| `initial_expectation` | yes | Credit expected from the first observation. |
| `max_score` | no | A ceiling on the score; reaching it completes the Episode. |
| `weigh_outstanding` | no | Fit against the stated outstanding credit. Default `false`. |

Each unit returns one observation:

- `AccumulationObservation(score, outstanding=None)`: the credit held after the
  unit and, when the caller can state it, the credit the goal still offers.
- `AccumulationObservation.failed()`: the unit could not be evaluated. It holds
  the previous score, so it is an observation that gained nothing.

The registered functions are `rarefaction.accumulation_yield_v1`
(`estimate_accumulation_yield(score_record, parameters, outstanding_history=None)`)
and `controller_composition.compose_accumulation_controller`. Both are in the
EpisodeBuilder catalog with their parameter schema.

`initial_score` is the credit already held when a path opens: a number, or a
callable of the path for an Episode that opens under credit earned elsewhere.
Without it, a child reporting a shared score would count credit it did not earn
as its first gain.

## Not ported

- In `episode_workflow` the root observes every descendant unit, and a stopped
  ancestor stops its descendants. That wiring lives in its engine and is not
  part of this transfer. Here each Episode path keeps its own record: a
  child's units are not observations of its parent, and the parent observes
  one unit per child return, as with the other controllers.
- The source estimator lets `initial_expectation` default to `max_score`. The
  binding here requires it.

## Limits

- A step commits no Goal identities. An Episode whose units carry a Goal
  proposal fails with the method loop's existing error instead of silently
  committing nothing.
- The caller owns the score and the outstanding credit. The estimator does not
  check that they describe the same goal.
- The initial expectation is a setting, not a measurement.

## Checks

```bash
scripts/run_tests.sh \
  tests/numeric_control_library/test_accumulation_yield.py \
  tests/episode_builder/test_accumulation_catalog.py
```

The tests compare the copied file with its recorded hash, check the fitted
expectation against the formulas above, and run the registered composition
inside the real Episode loop.
