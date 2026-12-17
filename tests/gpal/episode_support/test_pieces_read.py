"""What an Episode folder's message functions read against what they are handed, and whether its summary keeps each go."""

import copy
import json
from pathlib import Path

import pytest

from gpal.episodic_workflow.episode_support.file_tools import write_file
from gpal.episodic_workflow.episode_support.model_asking import ask_model
from gpal.episodic_workflow.episode_support.pieces_read import (
    CREDIT_FILE,
    FILES,
    REPORT_FILE,
    SUMMARY_FILE,
    TRACE_CHARS,
    pieces_read,
    pieces_read_of_folder,
)
from gpal.episodic_workflow.episode_support.terminal_command import run_command
from episode_runtime.episode_folder import loaded

FOLDER = Path(__file__).parent / "episode_folders" / "lines_in_files_with_word"


def _library(function):
    return f"{function.__module__}.{function.__qualname__}"


OFFERS = {"answer": "the answer"}
GIVEN = {"question": "which species flowers first", "files": ["a.csv", "b.csv"]}


def _command_go(number, command, output):
    return {
        "go": number,
        "outcome": {"output": output, "ran": command},
        "calls": [
            {
                "call": 1,
                "tool": "run_command",
                "library": _library(run_command),
                "arguments": {"command": command},
                "returned": {"command": command, "exit_code": 0, "output": output},
            }
        ],
    }


def _write_go(number, path):
    return {
        "go": number,
        "outcome": {"wrote": path},
        "calls": [
            {
                "call": 1,
                "tool": "write_file",
                "library": _library(write_file),
                "arguments": {"path": path, "text": "print(1)\n"},
                "returned": {"path": path, "written": 9, "error": None},
            }
        ],
    }


GOES = [_command_go(number, f"python step_{number}.py --seed {number}", f"rows {number}") for number in range(1, 4)]


def _counting_summary(given, outcomes):
    return {"goes": len(outcomes)}


def _credit_of_goes(summary):
    return float(summary["goes"])


def _report(summary, asked):
    return {"found": {}, "not_settled": {piece: "not yet settled" for piece in asked}, "needs": []}


def _read(internal_summary=_counting_summary, credit=_credit_of_goes, final_to_parent=_report, goes=GOES, given=GIVEN):
    return pieces_read(internal_summary, credit, final_to_parent, given, ["answer"], goes, OFFERS, "copier")


# --- credit --------------------------------------------------------------------------------------------------------


def test_a_credit_that_reads_a_piece_no_summary_holds_is_named_with_that_piece():
    def credit(summary):
        return float(summary.get("decisive", 0)) + summary["goes"] * 0

    found = _read(credit=credit)
    assert found["findings"][CREDIT_FILE]["read_never_held"] == ["decisive"]
    assert found["findings"][CREDIT_FILE]["moved"] is False
    assert "decisive" in found["by_file"][CREDIT_FILE]
    assert "could not move" in found["by_file"][CREDIT_FILE]


def test_a_credit_that_reads_only_what_the_summary_holds_is_clean():
    found = _read()
    credit_found = found["findings"][CREDIT_FILE]
    assert credit_found["read_never_held"] == []
    assert credit_found["read"] == ["goes"]
    assert credit_found["values"] == [float(k) for k in range(len(GOES) + 1)]
    assert credit_found["moved"] is True
    assert "nothing was found" in found["by_file"][CREDIT_FILE]


def test_a_nested_read_is_named_by_its_path():
    def internal_summary(given, outcomes):
        return {
            "findings": {"Arabidopsis thaliana": {"status": "open"}},
            "evidence": [{"lines": 3}, {"lines": 4}],
        }

    def credit(summary):
        entry = summary["findings"]["Arabidopsis thaliana"]
        weight = sum(item.get("weight", 1) for item in summary["evidence"])
        return float(entry.get("settled", False)) + weight * 0

    credit_found = _read(internal_summary=internal_summary, credit=credit)["findings"][CREDIT_FILE]
    assert credit_found["read_never_held"] == ["evidence[].weight", "findings.Arabidopsis thaliana.settled"]
    assert "findings.Arabidopsis thaliana" in credit_found["read"]


def test_a_read_with_a_default_is_still_a_read():
    def credit(summary):
        return float(summary.get("score", 0))

    assert _read(credit=credit)["findings"][CREDIT_FILE]["read_never_held"] == ["score"]


def test_in_is_a_read_of_the_piece():
    def credit(summary):
        return 1.0 if "answer_letter" in summary else 0.0

    assert _read(credit=credit)["findings"][CREDIT_FILE]["read_never_held"] == ["answer_letter"]


# --- the recording mapping behaves as a plain dict -----------------------------------------------------------------

NESTED = {"goes": 2, "findings": {"b": {"status": "open"}, "a": {"status": "settled"}}, "evidence": [{"lines": 3}]}

WHOLE_READS = {
    "iterate": lambda m: [key for key in m],
    "keys": lambda m: sorted(m.keys()),
    "values": lambda m: [json.dumps(value, sort_keys=True) for value in m.values()],
    "items": lambda m: sorted((key, json.dumps(value, sort_keys=True)) for key, value in m.items()),
    "len": lambda m: len(m),
    "truth": lambda m: bool(m),
    "equal": lambda m: m == copy.deepcopy(NESTED),
    "equal_reflected": lambda m: copy.deepcopy(NESTED) == m,
    "not_equal": lambda m: m != {"goes": 2},
    "json": lambda m: json.dumps(m, sort_keys=True),
    "json_indented": lambda m: json.dumps(m, indent=2),
    "repr": lambda m: repr(m),
    "str_nested": lambda m: str(m["findings"]),
    "copy": lambda m: (type(copy.copy(m)).__name__, copy.copy(m) == NESTED),
    "copy_method": lambda m: (type(m.copy()).__name__, m.copy() == NESTED),
    "deepcopy": lambda m: (type(copy.deepcopy(m)).__name__, json.dumps(copy.deepcopy(m), sort_keys=True)),
    "deepcopy_then_change": lambda m: (lambda c: (c.update(goes=9), m["goes"]))(copy.deepcopy(m)),
    "dict": lambda m: (type(dict(m)).__name__, dict(m) == NESTED),
    "unpack": lambda m: {**m, "more": 1} == {**NESTED, "more": 1},
    "union": lambda m: (m | {"more": 1}) == (NESTED | {"more": 1}),
    "reversed": lambda m: list(reversed(m)),
    "isinstance": lambda m: (isinstance(m, dict), isinstance(m["findings"], dict), isinstance(m["evidence"][0], dict)),
    "sorted_nested": lambda m: sorted(m["findings"], key=lambda name: m["findings"][name]["status"]),
    "pop_default": lambda m: (m.pop("absent", "none"), m.setdefault("goes", 0), m.get("absent", 7)),
    "missing_key": lambda m: _raised(lambda: m["absent"]),
    "unhashable_key": lambda m: _raised(lambda: m.get(["a"])),
}


def _raised(call):
    try:
        return ("returned", call())
    except Exception as exc:
        return ("raised", type(exc).__name__, str(exc))


@pytest.mark.parametrize("read", sorted(WHOLE_READS))
def test_the_recording_mapping_gives_what_a_plain_dict_gives(read):
    function = WHOLE_READS[read]
    on_plain = function(copy.deepcopy(NESTED))
    on_recording = []

    def credit(summary):
        on_recording.append(function(summary))
        return 0.0

    found = _read(internal_summary=lambda given, outcomes: copy.deepcopy(NESTED), credit=credit, goes=[])
    assert on_recording == [on_plain]
    assert found["findings"][CREDIT_FILE]["raised"] == []


@pytest.mark.parametrize(
    "read", ["iterate", "keys", "values", "items", "len", "equal", "equal_reflected", "json", "repr", "copy", "deepcopy", "dict"]
)
def test_a_read_of_the_whole_mapping_is_recorded_as_reading_the_whole(read):
    def credit(summary):
        WHOLE_READS[read](summary)
        return 0.0

    found = _read(internal_summary=lambda given, outcomes: copy.deepcopy(NESTED), credit=credit, goes=[])
    assert "" in found["findings"][CREDIT_FILE]["read_whole"]
    assert found["findings"][CREDIT_FILE]["read_never_held"] == []


# --- does the summary remember what a go did -----------------------------------------------------------------------


def test_a_summary_that_carries_each_goes_command_is_fully_remembered():
    def internal_summary(given, outcomes):
        return {"ran": [outcome["ran"] for outcome in outcomes], "rows": [outcome["output"] for outcome in outcomes]}

    found = _read(internal_summary=internal_summary)
    assert found["shares"]["remembered_share"] == 1.0
    assert found["shares"]["changed_share"] == 1.0
    assert found["findings"][SUMMARY_FILE]["no_trace"] == []
    assert "nothing was found" in found["by_file"][SUMMARY_FILE]


def test_a_summary_that_carries_nothing_of_a_go_names_the_go_and_its_step():
    goes = GOES + [_write_go(len(GOES) + 1, "train_model.py")]
    found = _read(goes=goes)
    summary_found = found["findings"][SUMMARY_FILE]
    assert found["shares"]["remembered_share"] == 0.0
    assert summary_found["goes_that_took_a_step"] == len(goes)
    named = {go["go"]: go["steps"] for go in summary_found["no_trace"]}
    assert named == {
        **{entry["go"]: [f"ran {entry['calls'][0]['arguments']['command']}"] for entry in GOES},
        len(goes): ["wrote train_model.py"],
    }
    assert f"go {len(goes)}: wrote train_model.py" in found["by_file"][SUMMARY_FILE]


def test_a_summary_that_holds_a_run_copied_from_what_the_tools_returned_remembers_the_go():
    line = "accuracy 0.81 on the held out split"
    assert len(line) >= TRACE_CHARS
    goes = [_command_go(1, "python train.py", f"loading\n{line}\ndone")]

    def internal_summary(given, outcomes):
        return {"last": [o["output"].splitlines()[1] for o in outcomes]}

    found = _read(internal_summary=internal_summary, goes=goes)
    assert found["shares"]["remembered_share"] == 1.0
    assert 0 < found["shares"]["carried_share"] < 1


def test_a_summary_that_does_not_change_after_a_go_is_named():
    def internal_summary(given, outcomes):
        return {"question": given["question"]}

    found = _read(internal_summary=internal_summary)
    assert found["shares"]["changed_share"] == 0.0
    assert [go["go"] for go in found["findings"][SUMMARY_FILE]["not_changed"]] == [entry["go"] for entry in GOES]


def test_a_run_with_no_go_that_took_a_step_has_no_shares():
    asked_only = {
        "go": 1,
        "outcome": {"choice": "read"},
        "calls": [{"call": 1, "tool": "ask_model", "library": _library(ask_model), "arguments": {}, "returned": {"a": 1}}],
    }
    raised = {
        "go": 2,
        "outcome": {"nothing_done": True},
        "calls": [{"call": 1, "tool": "run_command", "library": _library(run_command), "arguments": {}, "raised": "X: y"}],
    }
    for goes in ([], [asked_only, raised]):
        found = _read(goes=goes)
        assert found["shares"] == {"changed_share": None, "remembered_share": None, "carried_share": None}
        assert found["findings"][SUMMARY_FILE]["goes_that_took_a_step"] == 0


# --- internal_summary ----------------------------------------------------------------------------------------------


def test_an_internal_summary_that_reads_an_outcome_key_no_outcome_holds_is_named():
    def internal_summary(given, outcomes):
        return {"results": [outcome.get("result") for outcome in outcomes], "topic": given.get("topic")}

    found = _read(internal_summary=internal_summary)
    assert found["findings"][SUMMARY_FILE]["outcome_read_never_held"] == ["result"]
    assert found["findings"][SUMMARY_FILE]["given_optional_absent"] == ["topic"]
    assert "result" in found["by_file"][SUMMARY_FILE]


def _search_go(number, hits):
    go = _command_go(number, f"grep -c bloom part_{number}.txt", f"{hits}")
    go["outcome"] = {"hits": hits, "output_tail": f"{hits}"}
    return go


def test_a_summary_and_a_task_that_do_not_agree_on_names_are_said_as_a_pair():
    def internal_summary(given, outcomes):
        return {"total": sum(o.get("total_hits", 0) for o in outcomes), "refused": [o.get("rejected") for o in outcomes]}

    found = _read(internal_summary=internal_summary, goes=[_search_go(1, 10), _search_go(2, 4)])
    summary_found = found["findings"][SUMMARY_FILE]
    assert summary_found["outcome_held_never_read"] == ["hits", "output_tail"]
    assert summary_found["outcome_read_never_held"] == ["rejected", "total_hits"]
    sentence = found["by_file"][SUMMARY_FILE]
    assert "held hits and output_tail, which it never read" in sentence
    assert "it read rejected and total_hits, which no outcome held" in sentence


def test_an_optional_piece_absent_in_this_run_is_a_finding_and_not_said():
    def internal_summary(given, outcomes):
        return {
            "ran": [o["ran"] for o in outcomes],
            "rows": [o["output"] for o in outcomes],
            "refused": [o.get("rejected") for o in outcomes],
        }

    found = _read(internal_summary=internal_summary)
    summary_found = found["findings"][SUMMARY_FILE]
    assert summary_found["outcome_read_never_held"] == ["rejected"]
    assert summary_found["outcome_held_never_read"] == []
    assert "rejected" not in found["by_file"][SUMMARY_FILE]
    assert "nothing was found" in found["by_file"][SUMMARY_FILE]


def test_a_summary_that_reads_the_whole_outcome_leaves_nothing_never_read():
    def internal_summary(given, outcomes):
        return {"last": json.dumps(outcomes[-1]) if outcomes else None}

    found = _read(internal_summary=internal_summary, goes=[_search_go(1, 10)])
    assert found["findings"][SUMMARY_FILE]["outcome_held_never_read"] == []
    assert found["findings"][SUMMARY_FILE]["read_nothing_the_task_returned"] is False


def test_a_piece_read_by_name_carries_the_pieces_inside_it():
    goes = [_command_go(1, "python count.py", "n 3")]
    goes[0]["outcome"] = {"sheet": {"value": 0.3, "n": 10}, "spare": {"note": "x"}}

    def internal_summary(given, outcomes):
        return {"sheets": [o["sheet"] for o in outcomes]}

    assert _read(internal_summary=internal_summary, goes=goes)["findings"][SUMMARY_FILE]["outcome_held_never_read"] == ["spare"]


LONG_TAIL = "grep: 10 matching lines in part_1.txt"


def _tailed_go(number, hits):
    go = _search_go(number, hits)
    go["outcome"] = {"hits": hits, "did": "searched", "output_tail": f"{LONG_TAIL} (go {number})"}
    return go


TAILED = [_tailed_go(1, 10), _tailed_go(2, 4)]


def test_a_summary_that_keeps_each_outcome_whole_drops_nothing():
    for internal_summary in (
        lambda given, outcomes: {"goes": [o for o in outcomes if "did" in o]},
        lambda given, outcomes: {"goes": list(outcomes)},
    ):
        found = _read(internal_summary=internal_summary, goes=TAILED)
        summary_found = found["findings"][SUMMARY_FILE]
        assert summary_found["outcome_held_never_read"] == []
        assert summary_found["read_nothing_the_task_returned"] is False
        assert "dropped" not in found["by_file"][SUMMARY_FILE]
        assert "read nothing the task returned" not in found["by_file"][SUMMARY_FILE]


def test_a_summary_that_keeps_the_last_outcome_whole_has_nothing_of_it_never_read():
    goes = [_search_go(1, 10), _tailed_go(2, 4)]

    def internal_summary(given, outcomes):
        return {"last": outcomes[-1] if outcomes else None}

    summary_found = _read(internal_summary=internal_summary, goes=goes)["findings"][SUMMARY_FILE]
    assert set(summary_found["outcome_held_never_read"]).isdisjoint(goes[-1]["outcome"])


def test_a_summary_that_keeps_only_a_long_text_piece_has_that_piece_carried_and_the_others_listed():
    def internal_summary(given, outcomes):
        return {"tails": [dict.get(o, "output_tail") for o in outcomes]}

    found = _read(internal_summary=internal_summary, goes=TAILED)
    summary_found = found["findings"][SUMMARY_FILE]
    assert summary_found["outcome_held_never_read"] == ["did", "hits"]
    assert summary_found["read_nothing_the_task_returned"] is False


def test_a_short_value_that_equals_something_in_the_summary_is_still_listed_when_not_read():
    def internal_summary(given, outcomes):
        return {"tails": [o["output_tail"] for o in outcomes], "counted": 10, "state": "searched"}

    summary_found = _read(internal_summary=internal_summary, goes=TAILED)["findings"][SUMMARY_FILE]
    assert summary_found["outcome_held_never_read"] == ["did", "hits"]


def test_a_summary_that_reads_nothing_the_outcomes_held_is_said_to_read_nothing_the_task_returned():
    def reads_an_absent_piece(given, outcomes):
        return {"results": [o.get("result") for o in outcomes]}

    for internal_summary in (reads_an_absent_piece, _counting_summary):
        found = _read(internal_summary=internal_summary)
        assert found["findings"][SUMMARY_FILE]["read_nothing_the_task_returned"] is True
        assert "it read nothing the task returned" in found["by_file"][SUMMARY_FILE]


def test_a_piece_of_given_looked_for_before_use_is_optional_and_absent_and_not_said():
    def asks(given, outcomes):
        return {"revising": given["revise"] if "revise" in given else None, "goes": [(o["ran"], o["output"]) for o in outcomes]}

    def falls_back(given, outcomes):
        return {"run": given.get("run"), "seed": given.pop("seed", 0), "goes": [(o["ran"], o["output"]) for o in outcomes]}

    for internal_summary, pieces in ((asks, ["revise"]), (falls_back, ["run", "seed"])):
        found = _read(internal_summary=internal_summary)
        summary_found = found["findings"][SUMMARY_FILE]
        assert summary_found["given_optional_absent"] == pieces
        assert summary_found["given_read_not_held"] == []
        assert summary_found["raised"] == []
        assert "of what the parent gave" not in found["by_file"][SUMMARY_FILE]
        assert "nothing was found" in found["by_file"][SUMMARY_FILE]


def test_a_piece_of_given_read_outright_and_absent_is_said_once():
    def internal_summary(given, outcomes):
        return {"revising": given["revise"]}

    found = _read(internal_summary=internal_summary)
    summary_found = found["findings"][SUMMARY_FILE]
    assert summary_found["given_read_not_held"] == ["revise"]
    assert [each["error"] for each in summary_found["raised"]] == ["KeyError: 'revise'"] * (len(GOES) + 1)
    sentence = found["by_file"][SUMMARY_FILE]
    assert "KeyError: 'revise'" in sentence
    assert "of what the parent gave" not in sentence


def test_a_piece_of_given_read_outright_and_absent_without_a_raise_is_said():
    def internal_summary(given, outcomes):
        try:
            return {"revising": given["revise"]}
        except KeyError:
            return {"revising": None}

    found = _read(internal_summary=internal_summary)
    assert "it reads revise of what the parent gave" in found["by_file"][SUMMARY_FILE]


def test_a_credit_that_reads_a_piece_with_a_fallback_that_no_summary_holds_is_still_named():
    found = _read(credit=lambda summary: float(summary.get("total_hits", 0)))
    credit_found = found["findings"][CREDIT_FILE]
    assert credit_found["read_never_held"] == ["total_hits"]
    assert credit_found["read_with_fallback"] == ["total_hits"]
    assert credit_found["read_outright"] == []
    assert "total_hits" in found["by_file"][CREDIT_FILE]


def test_how_the_report_read_the_summary_is_kept():
    def final_to_parent(summary, asked):
        answer = summary.get("answer") if "goes" in summary else summary["goes"]
        return {"found": {}, "not_settled": {piece: f"{answer} after {summary['goes']}" for piece in asked}, "needs": []}

    report_found = _read(final_to_parent=final_to_parent)["findings"][REPORT_FILE]
    assert report_found["read_outright"] == ["goes"]
    assert report_found["read_with_fallback"] == ["answer"]
    assert report_found["asked_whether_held"] == ["goes"]
    assert report_found["read_not_held"] == ["answer"]


def test_an_internal_summary_that_raises_at_some_k_is_a_finding_and_the_rest_is_still_read():
    def internal_summary(given, outcomes):
        if len(outcomes) == 2:
            raise KeyError("ran")
        return {"goes": len(outcomes)}

    found = _read(internal_summary=internal_summary)
    assert found["findings"][SUMMARY_FILE]["raised"] == [{"outcomes": 2, "error": "KeyError: 'ran'"}]
    assert found["findings"][CREDIT_FILE]["values"] == [0.0, 1.0, None, 3.0]
    assert found["findings"][REPORT_FILE]["on_summary"] == len(GOES)
    assert "after go 2" in found["by_file"][SUMMARY_FILE]


def test_an_internal_summary_that_returns_no_dict_is_a_finding():
    found = _read(internal_summary=lambda given, outcomes: [len(outcomes)])
    assert [each["outcomes"] for each in found["findings"][SUMMARY_FILE]["not_a_dict"]] == list(range(len(GOES) + 1))
    assert found["findings"][REPORT_FILE]["on_summary"] is None
    assert set(found["by_file"]) == set(FILES)


# --- final_to_parent -----------------------------------------------------------------------------------------------


def test_a_report_of_the_wrong_shape_is_a_finding():
    found = _read(final_to_parent=lambda summary, asked: {"answer": summary["goes"]})
    problems = found["findings"][REPORT_FILE]["report_problems"]
    assert problems
    assert "not one a run takes" in found["by_file"][REPORT_FILE]


def test_a_report_that_reads_what_the_summary_does_not_hold_is_named():
    def final_to_parent(summary, asked):
        return {"found": {"answer": summary.get("answer_letter")}, "not_settled": {}, "needs": []}

    found = _read(final_to_parent=final_to_parent)
    assert found["findings"][REPORT_FILE]["read_not_held"] == ["answer_letter"]
    assert found["findings"][REPORT_FILE]["report_problems"] == []


def test_a_report_that_raises_is_a_finding():
    found = _read(final_to_parent=lambda summary, asked: summary["answer"])
    assert found["findings"][REPORT_FILE]["raised"] == "KeyError: 'answer'"


# --- what a function does to what it is handed ---------------------------------------------------------------------


def test_a_function_that_changes_what_it_is_handed_does_not_change_what_the_next_call_sees():
    seen_given, seen_summaries = [], []

    def internal_summary(given, outcomes):
        seen_given.append(json.dumps(given, sort_keys=True))
        given.clear()
        for outcome in outcomes:
            outcome.pop("ran")
        return {"goes": len(outcomes), "list": [1, 2]}

    def credit(summary):
        seen_summaries.append(json.dumps(summary, sort_keys=True))
        summary["list"].append(3)
        summary["goes"] = -1
        return 0.0

    def final_to_parent(summary, asked):
        asked.clear()
        return {"found": {}, "not_settled": {"answer": f"{summary['goes']} goes"}, "needs": []}

    found = _read(internal_summary=internal_summary, credit=credit, final_to_parent=final_to_parent)
    assert seen_given == [json.dumps(GIVEN, sort_keys=True)] * (len(GOES) + 1)
    assert seen_summaries == [json.dumps({"goes": k, "list": [1, 2]}, sort_keys=True) for k in range(len(GOES) + 1)]
    assert found["findings"][SUMMARY_FILE]["changed_what_it_was_handed"] == list(range(len(GOES) + 1))
    assert found["findings"][CREDIT_FILE]["changed_what_it_was_handed"] == list(range(len(GOES) + 1))
    assert found["findings"][REPORT_FILE]["changed_what_it_was_handed"] is True
    assert found["findings"][REPORT_FILE]["report_problems"] == []
    assert GIVEN == {"question": "which species flowers first", "files": ["a.csv", "b.csv"]}
    assert all("ran" in entry["outcome"] for entry in GOES)


def test_whatever_the_functions_do_the_reading_does_not_raise():
    class Unreadable:
        def __repr__(self):
            raise RuntimeError("no repr")

        def __deepcopy__(self, memo):
            raise RuntimeError("no copy")

    class Unwritable:
        def __repr__(self):
            raise RuntimeError("no repr")

    def credit(summary):
        summary["itself"] = summary
        return float("nan")

    found = _read(
        internal_summary=lambda given, outcomes: {"thing": Unreadable()},
        credit=lambda summary: float("nan"),
        final_to_parent=lambda summary, asked: Unreadable(),
    )
    assert found["findings"][SUMMARY_FILE]["not_copied"]
    assert set(found["by_file"]) == set(FILES)

    found = _read(internal_summary=lambda given, outcomes: {"thing": Unwritable(), "goes": len(outcomes)}, credit=credit)
    assert found["findings"][CREDIT_FILE]["changed_what_it_was_handed"] == list(range(len(GOES) + 1))
    assert found["findings"][CREDIT_FILE]["not_a_number"]
    assert set(found["by_file"]) == set(FILES)


def test_a_credit_that_returns_no_finite_number_is_a_finding():
    found = _read(credit=lambda summary: "high")
    assert [each["outcomes"] for each in found["findings"][CREDIT_FILE]["not_a_number"]] == list(range(len(GOES) + 1))
    assert found["findings"][CREDIT_FILE]["moved"] is None


# --- a loaded folder -----------------------------------------------------------------------------------------------


def test_a_loaded_folder_is_read_as_its_own_functions_are():
    given = {"word": "bloom", "files": ["a.txt", "b.txt"], "measure": None}
    goes = [
        {
            "go": 1,
            "outcome": {"lines": 12},
            "calls": [
                {
                    "call": 1,
                    "tool": "run_command",
                    "library": _library(run_command),
                    "arguments": {"command": "cat -- a.txt | wc -l"},
                    "returned": {"command": "cat -- a.txt | wc -l", "exit_code": 0, "output": "12\n"},
                }
            ],
        }
    ]
    with loaded(FOLDER) as folder:
        parts = folder.parts
        by_folder = pieces_read_of_folder(folder, given, ["lines"], goes)
        by_parts = pieces_read(
            parts["internal_summary"].internal_summary,
            parts["credit"].credit,
            parts["final_to_parent"].final_to_parent,
            given,
            ["lines"],
            goes,
            parts["final_to_parent"].OFFERS,
            folder.name,
        )
    assert by_folder == by_parts
    assert by_folder["findings"][REPORT_FILE]["report_problems"] == []
