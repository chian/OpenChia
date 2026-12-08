"""Whether an Episode folder's plain functions answer the same when made again, and answer what a run can store."""

import textwrap
from pathlib import Path

from gpal.episodic_workflow.episode_support.functions_repeat import FILES, functions_repeat
from gpal.episodic_workflow.episode_support.pieces_read import CREDIT_FILE, REPORT_FILE, SUMMARY_FILE
from method_loop.episode_folder import loaded
from method_loop.episode_folder_messages import report_problems

READER_FILE = "messages/read_from_parent.py"
ESTIMATOR_FILE = "yield_estimator.py"
REFINE_CHILD = Path(__file__).resolve().parents[3] / "gpal" / "episodic_workflow" / "root" / "refine_child"

SOUND = {
    "goal.py": 'GOAL = "Count the goes."\nRESULT = "How many goes did something."\n',
    "task.py": 'async def go(summary, tools, children):\n    return {"did": len(summary["outcomes"]) + 1}\n',
    "credit.py": (
        'MEANING = "How many goes did something."\n\n\ndef credit(summary):\n    return float(len(summary["outcomes"]))\n'
    ),
    "yield_estimator.py": """
        FORMULA = "expected_next_gain = hoped / (goes + 1); stop below stop_below."
        SETTINGS = {"hoped": 1.0, "stop_below": 0.2}


        def fit(record, settings):
            expected = settings["hoped"] / (len(record) + 1)
            return {"fitted": True, "expected_next_gain": expected, "upper": expected}


        def should_stop(fit_result, settings):
            return fit_result["expected_next_gain"] < settings["stop_below"]
    """,
    "messages/read_from_parent.py": """
        ACCEPTS = {"number": "a number"}
        REQUIRED = ("number",)


        def read_from_parent(message):
            return dict(message["given"])
    """,
    "messages/internal_summary.py": 'def internal_summary(given, outcomes):\n    return {"given": given, "outcomes": outcomes}\n',
    "messages/final_to_parent.py": """
        OFFERS = {"count": "how many goes did something"}


        def final_to_parent(summary, asked):
            if not summary["outcomes"]:
                return {"found": {}, "not_settled": {piece: "no go was made" for piece in asked}, "needs": []}
            return {"found": {piece: len(summary["outcomes"]) for piece in asked}, "not_settled": {}, "needs": []}
    """,
    "episode.py": "TOOLS = {}\n",
}

MESSAGE = {"settle": "how many goes did something", "for": "a test", "asked": ["count"], "given": {"number": 3}}


def _goes(count=3):
    return [
        {
            "go": number,
            "outcome": {"did": number},
            "calls": [],
            "seconds": 0.1,
            "credit_before": float(number - 1),
            "credit_after": float(number),
            "fit": None,
            "stop": None,
        }
        for number in range(1, count + 1)
    ]


def _write(at: Path, replaced=None) -> Path:
    for file, source in {**SOUND, **(replaced or {})}.items():
        target = at / file
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(textwrap.dedent(source).lstrip(), encoding="utf-8")
    return at


def _read(tmp_path, replaced=None, goes=None):
    with loaded(_write(tmp_path / "counter", replaced)) as folder:
        return functions_repeat(folder, MESSAGE, _goes() if goes is None else goes)


def test_a_sound_folder_has_nothing_found_and_every_repeat_the_same(tmp_path):
    found = _read(tmp_path)

    assert found["findings"] == {file: [] for file in FILES}
    assert found["repeats_share"] == 1.0
    assert all("nothing was found" in found["by_file"][file] for file in FILES)
    # Each input is called at once again and once more after the others, so every function is called more often
    # than it has inputs; a summary is made before any go and after each.
    assert all(counted["calls"] > counted["inputs"] > 0 for counted in found["calls"].values())
    assert found["calls"]["internal_summary"]["inputs"] == len(_goes()) + 1
    assert found["calls"]["fit"]["inputs"] == len(_goes())


def test_a_credit_that_keeps_a_counter_between_calls_is_caught_with_both_values(tmp_path):
    credit = """
        MEANING = "Counts its own calls."
        _CALLS = []


        def credit(summary):
            _CALLS.append(1)
            return len(_CALLS) * 0.25
    """
    found = _read(tmp_path, {"credit.py": credit})

    said = " ".join(found["findings"][CREDIT_FILE])
    assert "called again at once on the summary before any go, returned 0.5 where it had returned 0.25" in said
    assert found["repeats_share"] < 1.0
    assert found["findings"][CREDIT_FILE][0] in found["by_file"][CREDIT_FILE]


def test_a_credit_that_keeps_the_most_seen_is_caught_only_after_the_other_inputs(tmp_path):
    credit = """
        MEANING = "The most goes seen."
        _MOST = [0]


        def credit(summary):
            _MOST[0] = max(_MOST[0], len(summary["outcomes"]))
            return float(_MOST[0])
    """
    said = " ".join(_read(tmp_path, {"credit.py": credit})["findings"][CREDIT_FILE])

    assert "called again at once" not in said
    assert "after the other inputs and functions had been called, returned 3.0 where it had returned 0.0" in said


def test_an_internal_summary_that_holds_the_time_is_caught_at_that_piece(tmp_path):
    summary = """
        import time


        def internal_summary(given, outcomes):
            return {"given": given, "outcomes": outcomes, "made_at": time.time_ns()}
    """
    found = _read(tmp_path, {"messages/internal_summary.py": summary})

    said = " ".join(found["findings"][SUMMARY_FILE])
    assert "called again at once" in said and "at made_at" in said


def test_a_fit_that_changes_the_record_it_was_handed_is_caught(tmp_path):
    estimator = SOUND["yield_estimator.py"].replace(
        "expected = settings", 'record[-1]["credit_after"] = -1.0\n            expected = settings'
    )
    found = _read(tmp_path, {"yield_estimator.py": estimator})

    said = " ".join(found["findings"][ESTIMATOR_FILE])
    assert "fit changed the record it was handed on the record up to go 1" in said
    assert "-1.0" in said


def test_a_read_from_parent_that_returns_a_set_is_caught_as_not_storable_with_where(tmp_path):
    reader = """
        ACCEPTS = {"number": "a number"}
        REQUIRED = ("number",)


        def read_from_parent(message):
            return {"number": message["given"]["number"], "pieces": {1, 2}}
    """
    said = " ".join(_read(tmp_path, {"messages/read_from_parent.py": reader})["findings"][READER_FILE])

    assert "is not JSON" in said and "the first piece that cannot be stored is pieces" in said


def test_a_report_that_offers_nothing_for_an_asked_piece_on_the_empty_summary_is_caught_in_the_runners_words(tmp_path):
    report = """
        OFFERS = {"count": "how many goes did something"}


        def final_to_parent(summary, asked):
            found = {piece: len(summary["outcomes"]) for piece in asked} if summary["outcomes"] else {}
            return {"found": found, "not_settled": {}, "needs": []}
    """
    found = _read(tmp_path, {"messages/final_to_parent.py": report})

    said = " ".join(found["findings"][REPORT_FILE])
    with loaded(tmp_path / "counter") as folder:
        refused = report_problems(folder, MESSAGE["asked"], {"found": {}, "not_settled": {}, "needs": []})
    assert refused and all(problem.rstrip(".") in said for problem in refused)
    assert "on the summary before any go" in said


def test_with_no_goes_the_cases_that_need_a_go_are_not_tried_and_nothing_is_found(tmp_path):
    found = _read(tmp_path, goes=[])

    assert found["findings"] == {file: [] for file in FILES}
    assert found["calls"]["fit"] == {"calls": 0, "inputs": 0}
    assert any("not tried" in said for said in found["skipped"][ESTIMATOR_FILE])
    assert "not tried" in found["by_file"][ESTIMATOR_FILE]
    assert found["repeats_share"] == 1.0


def test_a_function_that_raises_does_not_make_the_reading_raise(tmp_path):
    credit = 'MEANING = "Raises."\n\n\ndef credit(summary):\n    raise ZeroDivisionError("no credit")\n'
    estimator = SOUND["yield_estimator.py"].replace(
        "expected = settings", 'raise RuntimeError("no fit")\n            expected = settings'
    )

    raised_credit = _read(tmp_path / "a", {"credit.py": credit})
    raised_fit = _read(tmp_path / "b", {"yield_estimator.py": estimator})

    # pieces_read already says that credit raised: here it is a comparison skipped, not a finding.
    assert raised_credit["findings"][CREDIT_FILE] == []
    assert any("because it raised" in said for said in raised_credit["skipped"][CREDIT_FILE])
    assert "RuntimeError: no fit" in " ".join(raised_fit["findings"][ESTIMATOR_FILE])


def test_gpals_own_refining_episode_is_read_without_raising(tmp_path):
    tuned = _write(tmp_path / "counter")
    message = {
        "settle": "the settings of counter's stop rule",
        "for": "a test",
        "asked": ["settings"],
        "given": {"episode": "counter", "folder": str(tuned), "message": MESSAGE},
    }
    with loaded(REFINE_CHILD) as folder:
        found = functions_repeat(folder, message, [])

    assert set(found["by_file"]) == set(FILES)
    assert all(found["by_file"][file].startswith(f"{file}: ") for file in FILES)
