# Accumulation yield estimator

`numeric_control_library/accumulation.py` is an unchanged copy of
`credit_assignment/accumulation.py` from `chian/episode_workflow` (SHA-256
`ebed5b7b75dc4191eebe6f5a289f1a13f993307e5fbcfccd69e920b684ea85fd`).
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
after each completed unit. There is no window and no unit count.

| Term | Definition |
| --- | --- |
| Productive observation | Raised the score by at least `score_resolution`. |
| Dry observations, `d` | Observations since the last productive one. |
| Yielded, `a` | Productive observations plus `initial_productive`. |
| Missed, `b` | Dry observations before the last productive one, plus `initial_dry`. |
| Yielding rate | `a / (a + b)`. |
| Yield expectation | The chance that the present dry stretch is only a gap at that rate. |

`initial_productive` and `initial_dry` are where the curve starts. Every real
observation is added to them, so they set the first expectation and how slowly
early dry observations lower it; the record takes over as it grows. They have
no default: every binding states them.

The expectation and the stop rule take one of two forms.

| Selection | Yield expectation | Stops when |
| --- | --- | --- |
| Default | `(1 - a / (a + b)) ** d` | It is below `efficiency_fraction / (observations + 1) ** 2`, or the score reaches `max_score`. |
| `weigh_outstanding` | `B(a, b + d) / B(a, b)`, the same chance with the rate uncertain | It times the outstanding credit is below `score_resolution`, or nothing is outstanding. |

A gain restores the expectation to one. A stop on a falling expectation reports
`saturated`; a stop with nothing left to earn reports `complete`. Until an
observation states outstanding credit, a `weigh_outstanding` controller uses
the default form.

### Withdrawn credit

A record's score may fall. `accumulation_curve` selects what is judged: the
most credit ever held, or, while withdrawn credit is still outstanding, the
re-earning since the withdrawal. Re-earned credit is not new yield.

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
        "initial_productive": 12.0,
        "initial_dry": 288.0,
        "weigh_outstanding": True,
    },
)
grain = Grain("assessment", "one evidence acquisition", "credited findings", factory)
```

Each unit returns one observation:

- `AccumulationObservation(score, outstanding=None)`: the credit held after the
  unit and, when the caller can state it, the credit the goal still offers.
- `AccumulationObservation.failed()`: the unit could not be evaluated. It holds
  the previous score and counts as one dry observation.

The registered functions are `rarefaction.accumulation_yield_v1`
(`estimate_accumulation_yield(score_record, parameters, outstanding=None)`) and
`controller_composition.compose_accumulation_controller`. Both are in the
EpisodeBuilder catalog with their parameter schema.

`initial_score` is the credit already held when a path opens: a number, or a
callable of the path for an Episode that opens under credit earned elsewhere.
Without it, a child reporting a shared score would count credit it did not earn
as its first gain.

## Limits

- Each Episode path keeps an independent record. A child's units are not
  observations of its parent; the parent observes one unit per child return,
  as with the other controllers. `episode_workflow` additionally passes every
  descendant unit up to the root and stops descendants when an ancestor stops.
  That wiring lives in its engine and is not part of this transfer.
- A step commits no Goal identities. An Episode whose units carry a Goal
  proposal fails with the method loop's existing error instead of silently
  committing nothing.
- The caller owns the score and the outstanding credit. The estimator does not
  check that they describe the same goal.
- The initial curve is a setting, not a measurement. The source repository
  chose its values by replaying recorded runs of one workflow.

## Checks

```bash
scripts/run_tests.sh \
  tests/numeric_control_library/test_accumulation_yield.py \
  tests/episode_builder/test_accumulation_catalog.py
```

The tests compare the copied file with its recorded hash, reproduce the source
repository's numerical cases, and run the registered composition inside the
real Episode loop.
