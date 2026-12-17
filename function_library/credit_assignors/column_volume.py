"""Credit for work whose results fall in several columns: a go earns the gain in the volume its columns' progress spans.

An Episode looking for causes of three kinds (in the code, in the settings, in
the data) keeps one column for each kind. A column's progress is how many
distinct results it has accepted over how many the column is expected to hold:

    progress = distinct accepted / max(expected total, distinct accepted)

so it runs from 0 to 1, and a result accepted twice counts once. A column
expected to hold nothing is complete from the start. The expected totals come
from whoever knows them: a finite list given by the task, or a yield estimator's
fit of how many results each column holds. They are never counted here.

The columns' progress together spans a volume, and a go earns the gain in that
volume: the volume after the go less the volume before it, both read on the
totals as they stood before the go (a total is raised only as far as the
results already accepted). Two volumes are given.

``dominated_volume`` is the product of the progress. It is zero while any
column is empty, so nothing is earned on one column until every other has
something.

``balanced_volume`` takes away that cliff:

    balanced volume = geometric mean(relaxation + progress) - relaxation

with relaxation ``1 / (2 C)`` for C columns unless another is given. It is 0
when every column is empty and 1 when every column is complete; a first result
in an empty column earns something even while the others are empty, and a
result in a lagging column earns more than the same result in a column far
ahead, so the credit pulls the Episode toward the columns it has left behind.
"""

from __future__ import annotations

import math
from typing import Callable, Iterable, Mapping, Sequence


def column_progress(
    accepted: Mapping[str, Iterable[str]],
    totals: Mapping[str, float],
) -> dict[str, float]:
    """Each column's distinct accepted results over its expected total, in the order of ``totals``.

    ``totals`` names the columns. A column ``accepted`` leaves out has accepted nothing; a column it names that
    ``totals`` does not is refused, as is a result accepted in two columns, since it would be paid twice.
    """

    found = _distinct(accepted, totals)
    return {column: _share(len(found[column]), _total(totals, column)) for column in totals}


def dominated_volume(progress: Sequence[float]) -> float:
    """The volume the progress spans from the empty corner: the product of the columns' progress."""

    return math.prod(_progress_values(progress))


def volume_relaxation(columns: int) -> float:
    """The relaxation of the balanced volume when none is chosen: half of one column's share, ``1 / (2 C)``."""

    if isinstance(columns, bool) or not isinstance(columns, int) or columns < 1:
        raise ValueError("there must be at least one column")
    return 1.0 / (2.0 * columns)


def balanced_volume(progress: Sequence[float], relaxation: float | None = None) -> float:
    """``geometric mean(relaxation + progress) - relaxation``: 0 when all are empty, 1 when all are complete."""

    values = _progress_values(progress)
    shift = volume_relaxation(len(values)) if relaxation is None else float(relaxation)
    if not math.isfinite(shift) or shift <= 0.0:
        raise ValueError("the relaxation must be a positive number")
    shifted_mean = math.exp(sum(math.log(shift + value) for value in values) / len(values))
    return min(1.0, max(0.0, shifted_mean - shift))


def marginal_volume(
    before: Sequence[float],
    after: Sequence[float],
    volume: Callable[[Sequence[float]], float] = balanced_volume,
) -> float:
    """The gain in volume from one progress vector to the next; no column's progress may fall."""

    before_values = _progress_values(before)
    after_values = _progress_values(after)
    if len(before_values) != len(after_values):
        raise ValueError("before and after must have one progress per column")
    if any(later < earlier for earlier, later in zip(before_values, after_values)):
        raise ValueError("a column's progress cannot fall")
    return max(0.0, volume(after_values) - volume(before_values))


def go_credit(
    accepted_before: Mapping[str, Iterable[str]],
    accepted_in_go: Mapping[str, Iterable[str]],
    totals: Mapping[str, float],
    volume: Callable[[Sequence[float]], float] = balanced_volume,
) -> dict[str, object]:
    """What one go earned: the gain in volume from the results accepted before it to those accepted after it.

    ``totals`` are the expected totals as they stood before the go, so a go is never paid for moving the totals.
    The record keeps each column's progress before and after and the results the go added, so its line can say
    what it found.
    """

    before = _distinct(accepted_before, totals)
    in_go = _distinct(accepted_in_go, totals)
    after = {column: before[column] | in_go[column] for column in totals}
    owner = {result: column for column, results in before.items() for result in results}
    for column, results in in_go.items():
        for result in results:
            if owner.setdefault(result, column) != column:
                raise ValueError(f"result {result!r} was accepted in {owner[result]!r} and in {column!r}")
    scale = {column: max(_total(totals, column), len(after[column])) for column in totals}
    progress_before = {column: _share(len(before[column]), scale[column]) for column in totals}
    progress_after = {column: _share(len(after[column]), scale[column]) for column in totals}
    return {
        "credit": marginal_volume(list(progress_before.values()), list(progress_after.values()), volume),
        "progress_before": progress_before,
        "progress_after": progress_after,
        "new_results": {column: sorted(after[column] - before[column]) for column in totals},
    }


def _distinct(accepted: Mapping[str, Iterable[str]], totals: Mapping[str, float]) -> dict[str, set[str]]:
    if not totals:
        raise ValueError("there must be at least one column")
    unknown = sorted(set(accepted) - set(totals))
    if unknown:
        raise ValueError(f"results were accepted in columns with no expected total: {unknown}")
    found = {column: set(accepted.get(column, ())) for column in totals}
    seen: dict[str, str] = {}
    for column, results in found.items():
        for result in results:
            if seen.setdefault(result, column) != column:
                raise ValueError(f"result {result!r} was accepted in {seen[result]!r} and in {column!r}")
    return found


def _total(totals: Mapping[str, float], column: str) -> float:
    total = float(totals[column])
    if not math.isfinite(total) or total < 0.0:
        raise ValueError(f"the expected total of {column!r} must be a number at least 0")
    return total


def _share(found: int, total: float) -> float:
    scale = max(total, found)
    return 1.0 if scale == 0.0 else found / scale


def _progress_values(progress: Sequence[float]) -> tuple[float, ...]:
    values = tuple(float(value) for value in progress)
    if not values:
        raise ValueError("there must be at least one column")
    if any(not 0.0 <= value <= 1.0 for value in values):
        raise ValueError("every column's progress must be from 0 to 1")
    return values
