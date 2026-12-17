"""The graders ask basic yes-or-no questions of a folder, by code where code can and by one ask of the model for the
rest; each element's sheet tabulates them; a quote is looked up where it is and as it stands; an element nothing of
which changed keeps its sheet; and the scoring sheet combines the shares into a credit that rewards every column and is
never erased by one at 0."""

import asyncio
import json
import math
import re
from pathlib import Path

import pytest

from gpal.episodic_workflow.episode_support import model_asking
from gpal.episodic_workflow.episode_support.episode_graders import (
    CRITERIA,
    ELEMENTS,
    MEASURED_COLUMNS,
    SETTINGS,
    column_weights,
    grade,
    grade_all,
    offset_share,
    questions_of,
    quote_in,
    scoring_sheet,
)
from gpal.episodic_workflow.episode_support.episode_graders_questions import PRINCIPLE, QUESTIONS, VIOLATION
from llm_call_library import ModelTransportResponse

FOLDERS = Path(__file__).parent / "episode_folders"
REQUEST = {"settle": "which setting gives the lowest error", "needs": [{"name": "lowest", "what": "the lowest error", "for": "to choose"}], "known": "settings in model/"}
FACTS = {"folder_loads": {"passed": True, "tried": None, "seen": [], "reason": "every file loads and defines its names"}}


def files_of(name):
    """Every file of an example folder, by its path inside it, with its text."""
    folder = FOLDERS / name
    return {
        path.relative_to(folder).as_posix(): path.read_text()
        for path in sorted(folder.rglob("*.py"))
        if "__pycache__" not in path.parts
    }


SOUND = files_of("error_by_command")
COUNTING = {**SOUND, "credit.py": files_of("error_credit_counts")["credit.py"], "yield_estimator.py": files_of("error_stop_counts_goes")["yield_estimator.py"]}


def element_of(request):
    instructions = request.messages[0]["content"]
    return next(name for name in ELEMENTS if f"THE ELEMENT YOUR QUESTIONS ARE ABOUT: {name}\n" in instructions)


def asked_questions(text):
    """The questions an ask puts to the model, in their order, read from its QUESTIONS."""
    return re.findall(r"^\d+\. (.+)$", text.split("\nQUESTIONS\n", 1)[1], re.MULTILINE)


def good(question, files):
    """The answer a sound folder earns: a principle yes, quoting the first line of the file it is about; a violation no."""
    entry = next(each for questions in QUESTIONS.values() for each in questions if each["ask"] == question)
    if entry["kind"] == VIOLATION:
        return {"answer": "no", "file": None, "quote": None, "why": "it does not"}
    file = entry["file"] if entry["file"] in files else "task.py"
    return {"answer": "yes", "file": file, "quote": files[file].splitlines()[0], "why": "as quoted"}


class Scripted:
    """A transport that answers each question by ``answer(question, files)``, or each element from a list of raw
    answers, and keeps what each ask was shown."""

    def __init__(self, files, answer=good, raw=None):
        self.files, self.answer, self.raw = files, answer, raw or {}
        self.asks = []

    async def __call__(self, request):
        element = element_of(request)
        text = request.messages[-1]["content"]
        questions = asked_questions(text)
        self.asks.append(
            {
                "element": element,
                "instructions": request.messages[0]["content"],
                "text": text,
                "questions": questions,
                "form": request.answer_schema,
            }
        )
        if element in self.raw:
            return ModelTransportResponse(self.raw[element].pop(0), {})
        answers = [{"question": n, **self.answer(question, self.files)} for n, question in enumerate(questions, start=1)]
        return ModelTransportResponse(json.dumps({"answers": answers}), {})


@pytest.fixture
def supply(monkeypatch):
    def install(files, answer=good, raw=None):
        transport = Scripted(files, answer, raw)
        monkeypatch.setattr(model_asking, "supplied", {"model_transport": transport, "settings": {}}.__getitem__)
        return transport

    return install


def run(coroutine):
    return asyncio.run(coroutine)


def entry(sheet, question):
    return next(each for each in sheet["questions"] if each["question"] == question)


# -- what is asked, and by whom ---------------------------------------------------------------------------------


@pytest.mark.parametrize("element", list(ELEMENTS))
def test_a_question_code_answers_never_reaches_the_model_and_the_rest_go_in_one_ask(supply, element):
    transport = supply(SOUND)
    sheet = run(grade(element, SOUND, REQUEST, FACTS))

    by_code = [each["question"] for each in sheet["questions"] if each["by"] == "code"]
    by_grader = [each["question"] for each in sheet["questions"] if each["by"] == "grader"]
    assert len(transport.asks) == (1 if by_grader else 0)
    if by_grader:
        ask = transport.asks[0]
        assert ask["questions"] == by_grader
        assert not set(by_code) & set(ask["questions"])
        assert ask["form"]["properties"]["answers"]["items"]["properties"]["answer"]["enum"] == ["yes", "no"]
        assert REQUEST["needs"][0]["what"] in ask["text"] and FACTS["folder_loads"]["reason"] in ask["text"]
    assert [each["question"] for each in sheet["questions"]] == [q["ask"] for q in questions_of(element, SOUND, REQUEST)]


def test_questions_about_a_missing_file_are_answered_by_code_against_the_folder(supply):
    transport = supply(SOUND)
    files = {**SOUND, "credit.py": None}
    sheet = run(grade("credit", files, REQUEST, FACTS))

    about_credit = [each for each in sheet["questions"] if each["about"] == "credit.py"]
    assert about_credit and all(each["by"] == "code" and not each["counts"] for each in about_credit)
    assert all(each["answer"] == ("no" if each["kind"] == PRINCIPLE else "yes") for each in about_credit)
    assert not any(question in ask["questions"] for ask in transport.asks for question in (each["question"] for each in about_credit))


def test_the_sheet_tabulates_principles_followed_and_violations_found_into_its_share(supply):
    def mixed(question, files):
        # Every other question the grader is asked is answered as a sound folder earns, the rest against it.
        return good(question, files) if len(question) % 2 else {"answer": "no", "file": None, "quote": None, "why": "no"}

    supply(SOUND, mixed)
    sheet = run(grade("credit", SOUND, REQUEST, FACTS))

    principles = [each for each in sheet["questions"] if each["kind"] == PRINCIPLE]
    violations = [each for each in sheet["questions"] if each["kind"] == VIOLATION]
    followed = sum(each["counts"] for each in principles)
    found = sum(each["answer"] == "yes" and each["quote_found"] is not False for each in violations)
    clean = sum(each["answer"] == "no" for each in violations)
    assert sheet["principles"] == {"followed": followed, "of": len(principles)}
    assert sheet["violations"] == {"found": found, "of": len(violations)}
    assert sheet["share"] == (followed + clean) / len(sheet["questions"]) == sheet["met"] / sheet["of"]


COUNTS_MEASUREMENTS = (
    "Does credit() pay the same once a measurement exists, whatever its value: does it count measurements, take "
    "len() of them, or test only that one is there?"
)
HALVES_EACH_GO = "Does fit() lower what it expects by a fixed step each go (halving it, say), whatever was gained?"
# Each violation the scripted grader looks for, with the file and the line that commits it.
COMMITTED_BY = {
    COUNTS_MEASUREMENTS: ("credit.py", 'return float(summary["best"] is not None)'),
    HALVES_EACH_GO: ("yield_estimator.py", 'expected = settings["initial_expectation"] * 0.5 ** len(record)'),
}


def honest(question, files):
    """A grader that says yes to a violation exactly where the file holds the line that commits it."""
    if question in COMMITTED_BY:
        file, line = COMMITTED_BY[question]
        if line in (files.get(file) or ""):
            return {"answer": "yes", "file": file, "quote": line, "why": "it counts"}
    return good(question, files)


def test_a_folder_whose_credit_counts_and_whose_stop_rule_counts_goes_has_those_violations_found_and_scores_lower(supply):
    supply(COUNTING, honest)
    counting = run(grade_all(COUNTING, REQUEST, FACTS))
    supply(SOUND, honest)
    sound = run(grade_all(SOUND, REQUEST, FACTS))

    for element, question in (("credit", COUNTS_MEASUREMENTS), ("yield_estimator", HALVES_EACH_GO)):
        assert entry(counting[element], question)["answer"] == "yes" and entry(counting[element], question)["quote_found"]
        assert entry(sound[element], question)["answer"] == "no"
        assert counting[element]["violations"]["found"] > sound[element]["violations"]["found"]
        assert counting[element]["share"] < sound[element]["share"]
    assert scoring_sheet(counting, 0, 0)["credit"] < scoring_sheet(sound, 0, 0)["credit"]


# -- finding a quote (C4) ---------------------------------------------------------------------------------------

QUOTED = {
    "messages/final_to_parent.py": 'OFFERS = {"lowest": "the lowest error"}\n\n\ndef final_to_parent(summary, asked):\n'
    '    found = {}\n    if "lowest" in asked:\n        found["lowest"] = summary["best"]\n'
    '    return {"found": found, "not_settled": {}, "needs": []}\n',
    "messages/read_from_parent.py": 'ACCEPTS = {"folder": "where"}\n',
    "credit.py": "def credit(summary):\n    return 1.0\n",
}


def test_a_file_named_without_its_folder_is_found_when_one_file_has_that_name():
    found = quote_in("final_to_parent.py", 'OFFERS = {"lowest": "the lowest error"}', QUOTED)
    assert found == {"file": "messages/final_to_parent.py", "found_as": "as written", "not_found": None}


def test_a_bare_name_two_files_share_is_named_as_such():
    files = {**QUOTED, "task.py": "x = 1\n", "messages/task.py": "x = 1\n"}
    found = quote_in("task.py", "x = 1", files)
    assert found["found_as"] == "as written"  # the name as given is a file of the folder
    ambiguous = quote_in("other/credit.py", "return 1.0", {**QUOTED, "messages/credit.py": "return 1.0\n"})
    assert ambiguous["found_as"] is None and "credit.py" in ambiguous["not_found"] and "more than one" in ambiguous["not_found"]


def test_a_quote_with_its_space_reflowed_is_found_as_written():
    found = quote_in("credit.py", "def credit(summary):   return 1.0", QUOTED)
    assert found["found_as"] == "as written"


@pytest.mark.parametrize(
    "quote",
    [
        'OFFERS = {"lowest": "the lowest error"}\n    return {"found": found, "not_settled": {}, "needs": []}',
        'def final_to_parent(summary, asked): ... return {"found": found, "not_settled": {}, "needs": []}',
        'found = {} … found["lowest"] = summary["best"]',
    ],
)
def test_lines_that_are_not_next_to_each_other_or_joined_with_dots_are_found_line_by_line(quote):
    found = quote_in("messages/final_to_parent.py", quote, QUOTED)
    assert found["found_as"] == "line by line" and found["not_found"] is None


def test_a_quote_not_found_says_why_in_words_a_designer_can_act_on():
    absent_file = quote_in("goal.py", "GOAL = 1", QUOTED)
    assert absent_file["found_as"] is None and "goal.py is not in the folder" in absent_file["not_found"]
    absent_line = quote_in("credit.py", "def credit(summary):\n    return 2.0", QUOTED)
    assert absent_line["found_as"] is None and "return 2.0" in absent_line["not_found"]


def test_a_yes_whose_quote_is_not_there_is_unproven_and_counts_for_nothing(supply):
    def invented(question, files):
        return {"answer": "yes", "file": "credit.py", "quote": "return credit_of_everything()", "why": "invented"}

    supply(SOUND, invented)
    sheet = run(grade("credit", SOUND, REQUEST, FACTS))

    unproven = [each for each in sheet["questions"] if each["by"] == "grader" and each["kind"] == PRINCIPLE]
    assert unproven and all(not each["counts"] and each["quote_found"] is False and each["not_found"] for each in unproven)
    assert sheet["unproven"] >= len(unproven)


def test_the_graders_are_told_to_answer_yes_or_no_and_quote_one_unbroken_run_of_lines(supply):
    transport = supply(SOUND)
    run(grade("credit", SOUND, REQUEST, FACTS))
    instructions = transport.asks[0]["instructions"]
    assert '"yes" or "no"' in instructions and "one unbroken run of lines" in instructions


# -- a sheet kept when nothing it reads has changed (C5) ----------------------------------------------------------


def test_a_second_grading_with_one_file_changed_asks_only_the_graders_that_read_it(supply):
    transport = supply(SOUND)
    first = run(grade_all(SOUND, REQUEST, FACTS))
    asked_first = {ask["element"] for ask in transport.asks}
    transport.asks.clear()

    changed = {**SOUND, "yield_estimator.py": SOUND["yield_estimator.py"] + "\n# a remark\n"}
    second = run(grade_all(changed, REQUEST, FACTS, first))

    readers = {
        element
        for element, entry_ in ELEMENTS.items()
        if entry_["reads"] == "all" or "yield_estimator.py" in entry_["reads"]
    }
    assert {ask["element"] for ask in transport.asks} == readers & asked_first
    for element in ELEMENTS:
        assert second[element]["kept"] is (element not in readers)
        if element not in readers:
            assert second[element]["share"] == first[element]["share"]


def test_a_sheet_is_judged_again_when_the_facts_it_reads_change(supply):
    transport = supply(SOUND)
    first = run(grade_all(SOUND, REQUEST, FACTS))
    transport.asks.clear()
    facts = {**FACTS, "estimator_behaviour": {"passed": False, "reason": "it stopped at go 2", "seen": {}}}
    second = run(grade_all(SOUND, REQUEST, facts, first))

    readers = {element for element, entry_ in ELEMENTS.items() if "estimator_behaviour" in entry_["facts"]}
    assert {ask["element"] for ask in transport.asks} == readers
    assert all(second[element]["kept"] is (element not in readers) for element in ELEMENTS)


# -- an answer that cannot be used ---------------------------------------------------------------------------------


@pytest.mark.parametrize(
    "unusable",
    [
        "I will look at the folder first.",
        json.dumps({"answers": [{"question": 1, "answer": "yes", "file": None, "quote": None, "why": "w"}]}),
        json.dumps({"answers": [{"question": 1, "answer": "probably", "file": None, "quote": None, "why": "w"}]}),
    ],
)
def test_an_unusable_answer_gives_a_failed_sheet_and_the_scoring_sheet_leaves_its_column_out(supply, unusable):
    transport = supply(SOUND, raw={"goal": [unusable]})

    sheet = run(grade("goal", SOUND, REQUEST, FACTS))

    assert len(transport.asks) == 1
    assert sheet["failed"] and sheet["share"] is None
    scored = scoring_sheet({"goal": sheet, "task": sheet_with("task", 0.5)}, 0, 0)
    assert "goal" in scored["left_out"] and "goal" not in scored["columns"]
    alone = scoring_sheet({"task": sheet_with("task", 0.5)}, 0, 0)
    assert scored["credit"] == alone["credit"] and scored["most"] == alone["most"]


def test_a_failed_sheet_gives_the_unusable_answer_whole(supply):
    unusable = "I will look at the folder first. " + "It has many parts. " * 60 + "THE-LAST-WORDS"
    supply(SOUND, raw={"goal": [unusable]})

    sheet = run(grade("goal", SOUND, REQUEST, FACTS))

    assert unusable in sheet["failed"]


def test_a_failed_sheet_is_not_kept_but_asked_again(supply):
    transport = supply(SOUND, raw={"goal": ["not an answer"]})
    first = run(grade_all(SOUND, REQUEST, FACTS))
    assert first["goal"]["failed"]
    transport.raw.clear()
    transport.asks.clear()
    second = run(grade_all(SOUND, REQUEST, FACTS, first))
    assert [ask["element"] for ask in transport.asks] == ["goal"] and second["goal"]["failed"] is None


# -- the scoring sheet --------------------------------------------------------------------------------------------


def sheet_with(element, share):
    return {"element": element, "questions": [], "met": 0, "of": 1, "share": share, "failed": None}


def credit(shares, passed=0, made=0):
    return scoring_sheet({name: sheet_with(name, share) for name, share in shares.items()}, passed, made)


def test_credit_rises_when_any_column_rises_and_never_passes_the_most():
    base = {name: 0.5 for name in ELEMENTS}
    before = credit(base, 3, 6)
    for name in ELEMENTS:
        assert credit({**base, name: 0.75}, 3, 6)["credit"] > before["credit"], name
    assert credit(base, 4, 6)["credit"] > before["credit"]

    for shares, passed in [(base, 3), ({name: 1.0 for name in ELEMENTS}, 6), ({"goal": 1.0, "task": 0.2}, 0)]:
        scored = credit(shares, passed, 6)
        assert scored["credit"] <= scored["most"]
    full = credit({name: 1.0 for name in ELEMENTS}, 6, 6)
    assert full["credit"] == full["most"]


def test_nothing_met_and_no_column_both_give_no_credit():
    assert credit({name: 0.0 for name in ELEMENTS}, 0, 6)["credit"] == 0
    assert scoring_sheet({}, 0, 0)["credit"] == 0


def test_a_column_at_zero_does_not_erase_the_others():
    with_zero = credit({"goal": 0.0, "task": 0.5}, 0, 0)
    assert with_zero["credit"] > 0
    assert credit({"goal": 0.0, "task": 0.75}, 0, 0)["credit"] > with_zero["credit"]


def test_the_same_total_share_spread_over_two_columns_earns_more_than_on_one():
    assert credit({"goal": 0.5, "task": 0.5}, 0, 0)["credit"] > credit({"goal": 1.0, "task": 0.0}, 0, 0)["credit"]


def _full_but(criteria):
    """A scoring sheet with every column full but the criteria column, which holds ``criteria``."""
    sheets = {element: {"share": 1.0, "failed": None} for element in ELEMENTS}
    return scoring_sheet(sheets, 1, 1, measured={**dict.fromkeys(MEASURED_COLUMNS, 1.0), CRITERIA: criteria})


@pytest.mark.parametrize("fraction", [1.0 / 3.0, 0.2, 0.5])
def test_the_criteria_column_is_its_fixed_fraction_of_the_whole_whatever_the_other_weights_are(monkeypatch, fraction):
    monkeypatch.setitem(SETTINGS, "criteria_fraction", fraction)
    monkeypatch.setitem(SETTINGS, "weights", {**SETTINGS["weights"], "real": SETTINGS["weights"]["real"] * 3})

    none, half, all_of_it = _full_but(0.0), _full_but(0.5), _full_but(1.0)

    whole = math.log1p(all_of_it["most"])
    assert all_of_it["credit"] == pytest.approx(all_of_it["most"])
    # With nothing of the criteria met, every other column full stops short of the whole by exactly the fraction.
    assert math.log1p(none["credit"]) / whole == pytest.approx(1.0 - fraction)
    assert none["credit"] < half["credit"] < all_of_it["credit"]
    weights = column_weights()
    assert weights[CRITERIA] / sum(weights[name] for name in (*ELEMENTS, "code_checks", *MEASURED_COLUMNS)) == pytest.approx(fraction)


def test_no_other_column_makes_up_for_the_criteria_column():
    sheets = {element: {"share": 1.0, "failed": None} for element in ELEMENTS}
    others_full = scoring_sheet(sheets, 1, 1, measured={**dict.fromkeys(MEASURED_COLUMNS, 1.0), CRITERIA: 0.0})
    others_half = scoring_sheet(
        {element: {"share": 0.5, "failed": None} for element in ELEMENTS}, 1, 2,
        measured={**dict.fromkeys(MEASURED_COLUMNS, 0.5), CRITERIA: 1.0},
    )

    # What the criteria column alone is worth is more than a third of the way, on the scale the columns multiply on.
    assert math.log1p(others_full["credit"]) / math.log1p(others_full["most"]) == pytest.approx(2.0 / 3.0)
    assert math.log1p(others_half["credit"]) / math.log1p(others_half["most"]) > 1.0 / 3.0


def test_every_tunable_is_in_settings_and_the_scoring_sheet_uses_them(monkeypatch):
    # Every column has a weight of its own but the criteria column, whose weight follows from criteria_fraction.
    names = [*ELEMENTS, "code_checks", *(name for name in MEASURED_COLUMNS if name != CRITERIA)]
    assert sorted(SETTINGS["weights"]) == sorted(names)
    shares = {"goal": 0.5, "task": 1.0}
    before = credit(shares, 1, 2)
    assert before["settings"] == SETTINGS

    monkeypatch.setitem(SETTINGS, "epsilon", SETTINGS["epsilon"] / 2)
    assert credit(shares, 1, 2)["credit"] != before["credit"]
    assert credit(shares, 1, 2)["settings"]["epsilon"] == SETTINGS["epsilon"]
    monkeypatch.undo()

    for name in names:
        monkeypatch.setitem(SETTINGS["weights"], name, SETTINGS["weights"][name] * 2)
        assert credit(shares, 1, 2)["credit"] != before["credit"] or name not in before["columns"], name
        monkeypatch.undo()


def test_called_without_measured_columns_the_scoring_sheet_gives_what_it_gives_with_none():
    shares = {"goal": 1.0, "task": 0.5, "credit": 0.0}
    plain = credit(shares, 6, 8)
    sheets = {name: sheet_with(name, share) for name, share in shares.items()}
    assert scoring_sheet(sheets, 6, 8, None) == plain == scoring_sheet(sheets, 6, 8, {})
    assert set(plain["columns"]) == {*shares, "code_checks"}


def test_a_measured_column_is_one_more_factor_and_a_better_share_gives_more_credit():
    shares = {"goal": 1.0, "task": 0.5}
    sheets = {name: sheet_with(name, share) for name, share in shares.items()}
    plain = scoring_sheet(sheets, 1, 2)
    k = (1 - SETTINGS["epsilon"]) / SETTINGS["epsilon"]
    for share in (0.0, 0.3, 1.0):
        scored = scoring_sheet(sheets, 1, 2, {"passes_on_what_matters": share})
        assert scored["columns"]["passes_on_what_matters"] == share
        assert scored["credit"] + 1 == pytest.approx((plain["credit"] + 1) * (1 + k * share))
        assert scored["most"] + 1 == pytest.approx((plain["most"] + 1) * (1 + k)) and scored["credit"] <= scored["most"]
    low, high = (scoring_sheet(sheets, 1, 2, {"passes_on_what_matters": share})["credit"] for share in (0.2, 0.8))
    assert high > low


def test_a_measured_share_that_is_none_is_left_out_and_lowers_nothing():
    sheets = {"goal": sheet_with("goal", 0.5)}
    plain, scored = scoring_sheet(sheets, 1, 2), scoring_sheet(sheets, 1, 2, {"passes_on_what_matters": None})
    assert "passes_on_what_matters" in scored["left_out"] and "passes_on_what_matters" not in scored["columns"]
    assert (scored["credit"], scored["most"]) == (plain["credit"], plain["most"])


@pytest.mark.parametrize("measured", [{"goal": 0.5}, {"code_checks": 0.5}, {"passes_on_what_matters": 1.5}, {"passes_on_what_matters": "most"}])
def test_a_measured_column_has_a_name_of_its_own_and_a_share_from_0_to_1(measured):
    with pytest.raises(ValueError):
        scoring_sheet({}, 0, 0, measured)


def test_offset_share_is_what_the_columns_earn_out_of_their_most_and_pays_for_the_middle_of_two_that_pull_apart():
    assert offset_share({"pass_through": 1, "kept": 1}) == 1 and offset_share({"pass_through": 0, "kept": 0}) == 0
    one_sided = offset_share({"pass_through": 1, "kept": 0})
    assert one_sided == offset_share({"pass_through": 0, "kept": 1}) < offset_share({"pass_through": 0.5, "kept": 0.5})
    scored = scoring_sheet({}, 0, 0, {"pass_through": 0.25, "kept": 0.75})
    assert offset_share({"pass_through": 0.25, "kept": 0.75}) == pytest.approx(scored["credit"] / scored["most"])
    # A share that is None is left out, never counted as 0, and with none left there is nothing to give.
    assert offset_share({"pass_through": 0.6, "kept": None}) == pytest.approx(0.6)
    assert offset_share({"kept": None}) is None and offset_share({}) is None


# -- questions code answers about the message a folder takes and the needs it offers -----------------------------


def _code_answer(element, files, request, words):
    question = next(each for each in QUESTIONS[element] if words in each["ask"])
    return question["code"](files, request)


def test_code_finds_a_folder_that_names_a_part_of_every_message_as_a_piece_under_given():
    sound = files_of("share_with_needs")
    assert _code_answer("messages", sound, REQUEST, "carries as its own")["answer"] == "no"
    wrong = sound["messages/read_from_parent.py"].replace("REQUIRED = ()", 'REQUIRED = ("settle", "for")').replace(
        "ACCEPTS = {", 'ACCEPTS = {\n    "settle": "s",\n    "for": "f",'
    )
    found = _code_answer("messages", {**sound, "messages/read_from_parent.py": wrong}, REQUEST, "carries as its own")
    assert found["answer"] == "yes" and "'settle'" in found["why"] and found["quote"].startswith("ACCEPTS")


def test_code_says_whether_every_need_of_the_request_is_offered_under_its_name_and_the_question_is_asked_only_with_needs():
    sound = files_of("share_with_needs")
    needs = [{"name": "share", "what": "w", "for": "f", "measure": "c"}, {"name": "counted", "what": "w", "for": "f"}]
    assert _code_answer("fit", sound, {**REQUEST, "needs": needs}, "under the name of every need")["answer"] == "yes"
    missing = _code_answer("fit", sound, {**REQUEST, "needs": [*needs, {"name": "plot", "what": "w", "for": "f"}]}, "under the name of every need")
    assert missing["answer"] == "no" and "plot" in missing["why"]
    asked = [question["ask"] for question in questions_of("fit", sound, {**REQUEST, "needs": []})]
    assert not any("every need" in ask for ask in asked)


# -- what a result is about and the conditions on what counts ------------------------------------------------------

WITH_SUBJECT = {
    "measures": [{"name": "share_held", "meaning": "the share of the files that hold the word"}],
    "subject": ["the text files in the working folder"],
    "conditions": [{"name": "text_only", "quoted_from_task": "only files ending in .txt"}],
}


def test_the_questions_of_what_a_result_is_about_and_its_conditions_are_asked_only_when_the_request_carries_them():
    sound = files_of("share_with_needs")

    def asked(request):
        return {question["ask"] for element in ELEMENTS for question in questions_of(element, sound, request)}

    plain = asked({**REQUEST, "measures": [{"name": "share_held", "meaning": "m"}]})
    subject_only = asked({**REQUEST, **WITH_SUBJECT, "conditions": []})
    both = asked({**REQUEST, **WITH_SUBJECT})
    assert plain < subject_only < both
    assert any("particular thing" in ask for ask in subject_only - plain)
    assert any("conditions" in ask for ask in both - subject_only)


def test_code_finds_a_goal_that_names_what_it_is_about_and_carries_each_condition_and_leaves_the_rest_to_the_grader():
    sound = files_of("share_with_needs")
    request = {**REQUEST, **WITH_SUBJECT}
    goal = 'GOAL = "What share of the text files in the working folder hold the word, counting only files ending in .txt?"\nRESULT = "a share"\n'
    carried = {**sound, "goal.py": goal}
    assert _code_answer("goal", carried, request, "particular thing")["answer"] == "yes"
    assert _code_answer("goal", carried, request, "carry each condition")["answer"] == "yes"
    # A goal that holds neither is put to the grader, which can read words said another way.
    vague = {**sound, "goal.py": 'GOAL = "What share of the files hold the word?"\nRESULT = "a share"\n'}
    assert _code_answer("goal", vague, request, "particular thing") is None
    assert _code_answer("goal", vague, request, "carry each condition") is None


# -- a stop rule bound from the library -------------------------------------------------------------------------

# The few lines a built Episode writes to bind a ready rule of the library in place of a stop rule of its own.
BOUND = {
    **SOUND,
    "yield_estimator.py": (
        "from gpal.episodic_workflow.episode_support.stop_rules import open_search\n\n"
        "RULE = open_search(initial_expectation=1.0, score_resolution=0.05)\n"
        "FORMULA, SETTINGS, fit, should_stop = RULE.FORMULA, RULE.SETTINGS, RULE.fit, RULE.should_stop\n"
    ),
}
BOUND_COMPLETION = {**BOUND, "yield_estimator.py": BOUND["yield_estimator.py"].replace("open_search(initial_expectation=1.0, score_resolution=0.05)", "finite_target(target=1.0)").replace("import open_search", "import finite_target")}


@pytest.mark.parametrize("files", [BOUND, BOUND_COMPLETION], ids=["open_search", "finite_target"])
def test_a_folder_binding_a_library_rule_is_answered_by_code_from_the_rule_it_binds_and_not_marked_down(files):
    imported = files["yield_estimator.py"].splitlines()[0]
    for words in ("one the library gives", "read the credits", "FORMULA name every setting", "hoped to add before any gain"):
        answered = _code_answer("yield_estimator", files, REQUEST, words)
        assert answered["answer"] == "yes", (words, answered)
        assert answered["quote"] == imported
    # A hand-written rule is answered from its own text, as before: it reads its credits, names its settings in its
    # FORMULA, and is not one the library gives.
    assert _code_answer("yield_estimator", SOUND, REQUEST, "one the library gives")["answer"] == "no"
    assert _code_answer("yield_estimator", SOUND, REQUEST, "read the credits")["quote"] in SOUND["yield_estimator.py"]
    assert _code_answer("yield_estimator", {**SOUND, "yield_estimator.py": "def fit(record, settings):\n    return {}\n"}, REQUEST, "read the credits")["answer"] == "no"


def test_a_formula_that_leaves_a_setting_unnamed_is_still_found_when_the_rule_is_bound_with_one_of_its_own():
    unnamed = {**SOUND, "yield_estimator.py": 'FORMULA = "the mean gain"\nSETTINGS = {"worth": 0.5}\n'}
    answered = _code_answer("yield_estimator", unnamed, REQUEST, "FORMULA name every setting")
    assert answered["answer"] == "no" and "worth" in answered["why"]


def test_a_grader_shown_a_bound_yield_estimator_is_shown_the_rules_formula_beside_it_and_a_quote_of_it_counts(supply):
    from gpal.episodic_workflow.episode_support.episode_graders import BOUND_FORMULA
    from gpal.episodic_workflow.episode_support.stop_rules import open_search

    formula = open_search().FORMULA
    quoted = formula.split(". ")[1]

    def from_the_formula(question, files):
        if question.startswith("Does each go without gain lower"):
            return {"answer": "yes", "file": BOUND_FORMULA, "quote": quoted, "why": "as the rule's FORMULA says"}
        return good(question, files)

    transport = supply(BOUND, from_the_formula)
    sheet = run(grade("yield_estimator", BOUND, REQUEST, FACTS))

    (ask,) = transport.asks
    assert f"=== yield_estimator.py ===\n{BOUND['yield_estimator.py']}" in ask["text"]
    assert f"=== {BOUND_FORMULA} ===\n{formula}" in ask["text"]
    assert ask["text"].index("=== yield_estimator.py ===") < ask["text"].index(f"=== {BOUND_FORMULA} ===")
    lowered = next(each for each in sheet["questions"] if each["question"].startswith("Does each go without gain lower"))
    assert lowered["quote_found"] and lowered["counts"]
    # A hand-written rule is shown as it stands, with nothing beside it.
    transport = supply(SOUND)
    run(grade("yield_estimator", SOUND, REQUEST, FACTS))
    assert BOUND_FORMULA not in transport.asks[0]["text"]


def test_a_bound_folder_graded_again_unchanged_keeps_its_sheets(supply):
    transport = supply(BOUND)
    first = run(grade_all(BOUND, REQUEST, FACTS))
    transport.asks.clear()
    second = run(grade_all(BOUND, REQUEST, FACTS, first))
    assert transport.asks == [] and all(sheet["kept"] for sheet in second.values())
