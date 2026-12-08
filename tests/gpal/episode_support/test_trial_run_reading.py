"""Reading a short real run of an Episode folder: what it showed, by the file of the folder whose job each thing is.

The goes are built by hand in the shape the runner hands a parent: {"go", "outcome", "calls", "seconds",
"credit_before", "credit_after", "fit", "stop"}, each call {"call", "tool", "library", "arguments"} with "returned" or
"raised".
"""

import pytest

from gpal.episodic_workflow.episode_support.file_tools import patch_file, read_file, write_file
from gpal.episodic_workflow.episode_support.model_asking import ask_model
from gpal.episodic_workflow.episode_support.terminal_command import run_command
from gpal.episodic_workflow.episode_support.trial_run_reading import (
    CREDIT,
    REPORT,
    TASK,
    YIELD_ESTIMATOR,
    read_trial_run,
)


def _library(function):
    return f"{function.__module__}.{function.__qualname__}"


RUN, READ, WRITE, ASK = (_library(function) for function in (run_command, read_file, write_file, ask_model))


def _command(text, exit_code=0, output="done"):
    return {"tool": "terminal", "library": RUN, "arguments": {"command": text},
            "returned": {"command": text, "exit_code": exit_code, "output": output}}


def _write(path):
    return {"tool": "write", "library": WRITE, "arguments": {"path": path, "text": "print(1)"},
            "returned": {"path": path, "written": 8, "error": None}}


def _read(path):
    return {"tool": "read", "library": READ, "arguments": {"path": path},
            "returned": {"path": path, "found": True, "text": "1|x", "first_line": 1, "lines_in_file": 1, "cut": False, "error": None}}


def _ask(**ended):
    return {"tool": "ask", "library": ASK, "arguments": {"role": "choose", "instructions": "pick", "text": "t"}, **ended}


REFUSED = {"raised": "Rejection: unusable_answer at choice: 'go' is not one of the choices"}


def _run(steps, credits=None, expected=0.02, stop_at=None, outcome=lambda number: {"step": number}):
    """One go per entry of ``steps`` (the go's calls), with its credit after it from ``credits`` (0 throughout when
    None), a fit that expects ``expected`` and a stop rule that says stop at go ``stop_at``."""

    credits = credits or [0.0] * len(steps)
    goes, before = [], 0.0
    for number, (calls, after) in enumerate(zip(steps, credits), start=1):
        goes.append({
            "go": number,
            "outcome": outcome(number),
            "calls": [{"call": index, **call} for index, call in enumerate(calls, start=1)],
            "seconds": float(number),
            "credit_before": before,
            "credit_after": after,
            "fit": {"fitted": True, "expected_next_gain": expected, "upper": expected},
            "stop": number == stop_at,
        })
        before = after
    return goes


def test_every_go_repeating_one_command_has_one_new_step_in_n_and_the_sentence_names_it():
    spaced = ["python train.py", "python  train.py", "python train.py ", "python\ttrain.py"]
    goes = _run([[_command(text)] for text in spaced])

    read = read_trial_run(goes)

    assert read[TASK]["new_steps_share"] == pytest.approx(1 / len(goes))
    assert read[TASK]["repeated"] == len(goes) - 1
    assert "python train.py" in read["by_file"][TASK]
    assert f"go 2 to go {len(goes)}" in read["by_file"][TASK]


def test_a_run_of_different_steps_has_every_step_new_and_counts_failed_commands():
    goes = _run([[_command("ls")], [_read("data.csv")], [_write("fit.py")], [_command("python fit.py", exit_code=1)]])

    read = read_trial_run(goes)

    assert read[TASK]["new_steps_share"] == 1.0
    assert read[TASK]["repeated"] == 0
    assert read[TASK]["goes_with_a_step"] == len(goes)
    assert (read[TASK]["commands"], read[TASK]["commands_failed"]) == (2, 1)
    assert "exited other than 0" in read["by_file"][TASK]


def test_a_go_that_only_asked_is_no_step_and_says_how_the_ask_ended():
    goes = _run([[_ask(**REFUSED)], [_ask(raised="ModelUnavailable: no answer")], [_ask()], [_ask(returned={"choice": "write"}), _write("a.py")]])

    read = read_trial_run(goes)

    assert read[TASK]["asked_model"] == len(goes)
    assert read[TASK]["asked_only"] == 3
    assert (read[TASK]["asked_only_refused"], read[TASK]["asked_only_not_back"]) == (1, 2)
    assert read[TASK]["goes_with_a_step"] == 1
    assert [entry["go"] for entry in read[TASK]["steps"]] == [4]
    assert "refused" in read["by_file"][TASK] and "did not come back" in read["by_file"][TASK]


def test_credit_that_never_rises_leaves_every_go_before_the_first_rise():
    goes = _run([[_write("a.py")], [_command("python a.py")], [_read("out.txt")]])

    read = read_trial_run(goes)

    assert read[CREDIT]["first_rise"] is None
    assert read[CREDIT]["goes_before_first_rise"] == len(goes)
    assert read[CREDIT]["rose_share"] == 0.0
    assert "did not rise on any" in read["by_file"][CREDIT]


def test_credit_that_rises_on_some_working_goes_gives_that_share():
    goes = _run([[_write("a.py")], [_command("python a.py")], [_ask(**REFUSED)], [_command("python a.py --more")], [_read("b")]],
                credits=[0.0, 1.0, 1.0, 2.0, 2.0])

    read = read_trial_run(goes)

    working = read[TASK]["goes_with_a_step"]
    assert read[CREDIT]["rose_at"] == [2, 4]
    assert read[CREDIT]["rose_share"] == pytest.approx(len(read[CREDIT]["rose_at"]) / working)
    assert read[CREDIT]["first_rise"] == 2
    assert read[CREDIT]["goes_before_first_rise"] == 1
    assert read[CREDIT]["most"] == read[CREDIT]["end"] == 2.0


def test_a_stop_before_any_rise_is_flagged_and_a_stop_after_gains_is_not():
    flat = read_trial_run(_run([[_write("m.py")]] * 3, stop_at=3, expected=0.019), ended_by="yield_stop")
    gained = read_trial_run(_run([[_command(f"step {n}")] for n in range(4)], credits=[1.0, 2.0, 2.0, 2.0], stop_at=4))

    assert flat[YIELD_ESTIMATOR]["stopped_before_any_rise"] is True
    assert flat[YIELD_ESTIMATOR]["stopped_at"] == 3
    assert flat[YIELD_ESTIMATOR]["expected_at_first_go"] == 0.019
    assert "go 3 before credit ever rose" in flat["by_file"][YIELD_ESTIMATOR]
    assert gained[YIELD_ESTIMATOR]["stopped_before_any_rise"] is False
    assert gained[YIELD_ESTIMATOR]["goes_after_last_gain"] == 4 - gained[YIELD_ESTIMATOR]["last_gain"]


def test_a_report_names_the_piece_found_and_the_piece_not_settled():
    report = {"found": {"score": 0.8}, "not_settled": {"error_bar": "only one run was made"}, "needs": []}

    read = read_trial_run(_run([[_command("python a.py")]]), report=report, asked=["score", "error_bar"])
    none = read_trial_run(_run([[_command("python a.py")]]), report=None, asked=["score"])

    assert read[REPORT]["found"] == ["score"]
    assert read[REPORT]["not_settled"] == ["error_bar"]
    assert "score" in read["by_file"][REPORT] and "error_bar" in read["by_file"][REPORT]
    assert none[REPORT]["reported"] is False
    assert "no report" in none["by_file"][REPORT]


@pytest.mark.parametrize(
    "goes",
    [
        [],
        "not a list",
        [None, 5, "go", {"calls": "x", "credit_before": "a", "credit_after": float("nan"), "fit": [1], "stop": "yes"},
         {"go": True, "calls": [None, {"library": 3, "returned": 1}, {"library": RUN, "arguments": "x", "raised": 5},
                               {"library": ASK, "raised": None}], "seconds": -1}],
    ],
)
def test_an_empty_or_malformed_run_reads_without_raising_and_gives_no_shares(goes):
    read = read_trial_run(goes, report="not a report", asked={"x": 1}, ended_by=7)

    assert read[TASK]["new_steps_share"] is None
    assert read[CREDIT]["rose_share"] is None
    assert set(read["by_file"]) == {TASK, CREDIT, YIELD_ESTIMATOR, REPORT}
    assert all(isinstance(sentence, str) and sentence for sentence in read["by_file"].values())


def test_runs_that_differ_only_in_the_keys_their_outcomes_hold_read_the_same():
    steps = [[_write("m.py")], [_ask(**REFUSED)], [_command("python m.py", output="loss 0.4\nsaved")], [_command("ls", output="saved")]]
    one = _run(steps, credits=[0.0, 0.0, 1.0, 1.0], outcome=lambda number: {"step": number, "wrote": True})
    other = _run(steps, credits=[0.0, 0.0, 1.0, 1.0], outcome=lambda number: {"refused": [number], "stop": "now", "found": {}})

    assert read_trial_run(one, ended_by="time_given") == read_trial_run(other, ended_by="time_given")


def test_different_commands_that_bring_back_the_first_gos_lines_have_few_new_lines_though_every_step_is_new():
    first = "id,x,y\n1,2,3\n2,3,4\n100 train.csv"
    goes = _run([
        [_command("head -5 train.csv; wc -l train.csv", output=first)],
        [_command("ls -la; echo ---; head -3 train.csv", output="id,x,y\n1,2,3\n\n2,3,4")],
        [_command("head -3  train.csv", output="  id,x,y\n1,2,3   \n2,3,4")],
        [_command("wc -l train.csv && head -2 train.csv", output="100   train.csv\nid,x,y\n1,2,3")],
        [{**_read("train.csv"), "returned": {**_read("train.csv")["returned"], "text": "     3|2,3,4\n     4|1,2,3"}}],
        [_command("cat train.csv | head -4", output=first)],
    ])

    read = read_trial_run(goes)
    lines = read[TASK]["returned_lines"]

    assert read[TASK]["new_steps_share"] == 1.0
    assert all(go["new_lines_share"] == 0.0 for go in lines[1:])
    assert read[TASK]["new_lines_share"] == pytest.approx(lines[0]["lines"] / sum(go["lines"] for go in lines))
    assert f"go 2 to go {len(goes)} returned only lines an earlier go had returned" in read["by_file"][TASK]


def test_a_run_whose_every_go_brings_back_lines_not_seen_before_has_every_line_new():
    goes = _run([[_command(f"python step{n}.py", output=f"loss {n}\nsaved model{n}.pt")] for n in range(5)])

    read = read_trial_run(goes)

    assert read[TASK]["new_lines_share"] == 1.0
    assert all(go["new_lines_share"] == 1.0 for go in read[TASK]["returned_lines"])
    assert "returned only lines" not in read["by_file"][TASK]


def test_a_go_whose_tools_returned_no_line_has_no_share_of_new_lines():
    mixed = read_trial_run(_run([[_command("ls", output="a.py")], [_write("b.py")], [_command("ls", output="   \n")]]))
    writes = read_trial_run(_run([[_write("a.py")], [_write("b.py")]]))

    assert [go["new_lines_share"] for go in mixed[TASK]["returned_lines"]] == [1.0, None, None]
    assert writes[TASK]["new_lines_share"] is None


def _patch(path):
    return {"tool": "patch", "library": _library(patch_file), "arguments": {"path": path, "old": "1", "new": "2"},
            "returned": {"path": path, "changed": True, "diff": "-1\n+2", "error": None}}


def test_a_file_written_on_five_goes_and_never_run_is_listed_and_said():
    goes = _run([[_write("train_model.py")]] * 5 + [[_read("notes")]])

    read = read_trial_run(goes)

    assert read[TASK]["files_written"] == [
        {"path": "train_model.py", "written_on": [1, 2, 3, 4, 5], "run_after_last_write": False, "run_on": []}
    ]
    assert read[TASK]["written_never_run"] == ["train_model.py"]
    assert "train_model.py was written on go 1 to go 5 and no command named it afterwards" in read["by_file"][TASK]


def test_a_file_run_after_its_last_write_is_not_said():
    goes = _run([[_write("train_model.py")], [_patch("./train_model.py"), _command("python train_model.py --folds 5")], [_read("out")]])

    read = read_trial_run(goes)

    assert read[TASK]["files_written"][0]["run_after_last_write"] is True
    assert read[TASK]["files_written"][0]["run_on"] == [2]
    assert read[TASK]["written_never_run"] == []
    assert "train_model.py" not in read["by_file"][TASK]


def test_a_file_written_again_after_it_was_last_run_reads_as_not_run_since():
    goes = _run([[_write("fit.py"), _command("python fit.py")], [_write("fit.py")], [_read("out")]])

    read = read_trial_run(goes)

    assert read[TASK]["files_written"][0]["run_on"] == [1]
    assert read[TASK]["written_never_run"] == ["fit.py"]
    assert "fit.py" in read["by_file"][TASK]


def test_the_base_name_inside_another_word_does_not_name_the_file():
    goes = _run([[_write("src/train_model.py")], [_command("ls mytrain_model.pyc train_model.py.bak")], [_read("out")]])
    named = _run([[_write("src/train_model.py")], [_command("cd src && python ./train_model.py")], [_read("out")]])

    assert read_trial_run(goes)[TASK]["written_never_run"] == ["src/train_model.py"]
    assert read_trial_run(named)[TASK]["written_never_run"] == []


def test_a_file_written_only_on_the_last_go_is_listed_and_not_said():
    goes = _run([[_command("ls")], [_write("final.py")]])

    read = read_trial_run(goes)

    assert read[TASK]["written_never_run"] == ["final.py"]
    assert "final.py" not in read["by_file"][TASK]


# -- a parent: a go that commissions a child, as the runner records it under the outcome's "commissioned" ------------


def _taken(child, request, taken):
    return {"child": child, "request": request, "taken": taken}


def _failed(child, request, words):
    return {"child": child, "request": request, "failed": words}


def _parent_run(commissioned, credits, asks=True):
    """One go per entry of ``commissioned`` (the runner's entries for that go), each go asking the model first."""

    calls = [[_ask(returned={"choice": "commission"})] if asks else [] for _ in commissioned]
    return _run(calls, credits=credits, outcome=lambda number: {"chose": "commission", "commissioned": commissioned[number - 1]})


def test_a_run_whose_every_go_commissions_a_child_that_comes_back_reads_as_working_goes():
    entries = [[_taken("model_search", {"model": name}, {"found": {"score": score}})] for name, score in (("a", 0.6), ("b", 0.7), ("c", 0.8))]
    commissioning = _parent_run(entries, credits=[1.0, 2.0, 3.0])
    without = [{**go, "outcome": {"chose": "commission"}} for go in commissioning]

    parent, plain = read_trial_run(commissioning), read_trial_run(without)

    assert parent[TASK]["asked_only"] == 0 < plain[TASK]["asked_only"] == len(commissioning)
    assert parent[TASK]["goes_with_a_step"] == len(commissioning) > plain[TASK]["goes_with_a_step"] == 0
    assert parent[CREDIT]["rose_share"] > 0 and plain[CREDIT]["rose_share"] is None
    assert "did nothing but ask" not in parent["by_file"][TASK] and "did nothing but ask" in plain["by_file"][TASK]
    assert parent[TASK]["steps"][0]["steps"] == [{"tool": "commission", "argument": "model_search"}]
    assert parent[TASK]["new_steps_share"] == 1.0
    assert parent[TASK]["new_lines_share"] == 1.0 and plain[TASK]["new_lines_share"] is None


def test_commissioning_the_same_child_with_the_same_request_is_a_repeat_and_with_another_request_is_not():
    same = [[_taken("model_search", {"model": "a"}, {"found": {"score": 0.6}})]] * 3
    other = [[_taken("model_search", {"model": name}, {"found": {"score": 0.6}})] for name in "abc"]

    repeated, varied = read_trial_run(_parent_run(same, [1.0, 1.0, 1.0])), read_trial_run(_parent_run(other, [1.0, 1.0, 1.0]))

    assert repeated[TASK]["repeated"] == len(same) - 1 and "commissioned model_search" in repeated["by_file"][TASK]
    assert varied[TASK]["repeated"] == 0
    # The same report taken again brings back no new line, whatever the request was.
    assert repeated[TASK]["returned_lines"][1]["new_lines"] == varied[TASK]["returned_lines"][1]["new_lines"] == 0


def test_a_commission_whose_child_failed_is_a_step_that_did_not_come_back():
    entries = [
        [_taken("model_search", {"model": "a"}, {"found": {"score": 0.6}})],
        [_failed("model_search", {"model": "b"}, "The run of root/model_search failed in task.py: line 3 raised KeyError: 'x'")],
    ]

    read = read_trial_run(_parent_run(entries, credits=[1.0, 1.0]))

    assert (read[TASK]["commissioned"], read[TASK]["commissions_not_back"]) == (2, 1)
    assert read[TASK]["goes_with_a_step"] == 1 and read[TASK]["asked_only"] == 0
    assert "failed or were refused" in read["by_file"][TASK] and "model_search on go 2" in read["by_file"][TASK]


def _child_goes(credits):
    return _run([[_command(f"python fit_{n}.py")] for n in range(len(credits))], credits=credits)


def _child_run(go, child, credits, child_runs=None, asked=("score",)):
    run = {"go": go, "child": child, "goes": _child_goes(credits),
           "report": {"found": {piece: 1 for piece in asked}, "not_settled": {}, "needs": []},
           "message": {"settle": "s", "for": "f", "asked": list(asked), "given": {}}, "ended_by": "yield_stop"}
    return run if child_runs is None else {**run, "child_runs": child_runs}


def test_passes_through_is_the_share_of_earning_child_runs_on_whose_go_the_parents_credit_rose():
    entries = [[_taken("model_search", {"n": 1}, {"found": {"score": 0.6}})], [_taken("data_check", {"n": 2}, {"found": {"rows": 9}})]]
    goes = _parent_run(entries, credits=[1.0, 1.0])
    runs = [_child_run(1, "model_search", [1.0, 2.0]), _child_run(2, "data_check", [0.0, 1.0])]

    read = read_trial_run(goes, child_runs=runs)
    alone = read_trial_run(goes)

    assert "children" not in alone
    assert read["children"]["passes_through"] == 0.5
    assert (read["children"]["earned"], read["children"]["passed"]) == (2, 1)
    sentence = read["by_file"][CREDIT]
    assert "data_check earned credit in its run commissioned on go 2" in sentence
    assert "did not reach this Episode's credit" in sentence and "model_search" not in sentence
    assert alone["by_file"][CREDIT] != sentence


def test_a_child_run_that_earned_nothing_is_no_reason_to_say_credit_did_not_pass_through():
    goes = _parent_run([[_taken("model_search", {"n": 1}, {"found": {"score": 0.6}})]], credits=[0.0])

    read = read_trial_run(goes, child_runs=[_child_run(1, "model_search", [0.0, 0.0])])

    assert read["children"]["earned"] == 0 and read["children"]["passes_through"] is None
    assert read["by_file"][CREDIT] == read_trial_run(goes)["by_file"][CREDIT]


def test_a_child_that_is_itself_a_parent_is_read_the_same_way_two_levels_down():
    # The child model_search commissions fit_one on its go 2; fit_one's credit rises, and model_search's does not.
    middle_goes = _parent_run([[], [_taken("fit_one", {"seed": 7}, {"found": {"loss": 0.2}})]], credits=[0.0, 0.0])
    grandchild = _child_run(2, "fit_one", [0.0, 1.0], asked=("loss",))
    middle = {**_child_run(1, "model_search", [0.0]), "goes": middle_goes, "child_runs": [grandchild]}
    top = _parent_run([[_taken("model_search", {"n": 1}, {"found": {"score": 0.6}})]], credits=[1.0])

    read = read_trial_run(top, child_runs=[middle])

    [middle_read] = read["children"]["runs"]
    assert (middle_read["go"], middle_read["child"]) == (1, "model_search")
    inner = middle_read["reading"]
    assert inner[TASK]["steps"] == [{"go": 2, "steps": [{"tool": "commission", "argument": "fit_one"}]}]
    [grand_read] = inner["children"]["runs"]
    assert grand_read["child"] == "fit_one" and grand_read["reading"][CREDIT]["rose_at"] == [2]
    assert grand_read["reading"][REPORT]["found"] == ["loss"]
    assert inner["children"]["passes_through"] == 0.0
    assert "fit_one earned credit in its run commissioned on go 2" in inner["by_file"][CREDIT]
    # This level's child earned nothing, so nothing is said of it here.
    assert read["children"]["earned"] == 0
