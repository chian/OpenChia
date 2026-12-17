"""The library's accumulation formula fits the most credit held so far.

The library's copy of the one test in ``tests/numeric_control_library/test_accumulation_yield.py`` that reads only
``accumulation.py``; the others go through ``numeric_control_library``'s controller and registry, which are not part of
this library.
"""

import pytest

from function_library.yield_estimators.accumulation import accumulation_curve, accumulation_yield


def test_curve_to_fit_is_the_most_credit_held_so_far():
    assert accumulation_curve([0, 1, 1, 2]) == (0, 1, 1, 2)
    assert accumulation_curve([0, 4, 2]) == (0, 4, 4)
    assert accumulation_curve([0, 4, 2, 3, 1, 1]) == (0, 4, 4, 4, 4, 4)
    assert accumulation_curve([0, 4, 2, 5]) == (0, 4, 4, 5)
    with pytest.raises(ValueError):
        accumulation_curve([])
    with pytest.raises(ValueError):
        accumulation_yield((0, 4, 2), initial_expectation=1.0)
