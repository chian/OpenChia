"""ask_model asks once, with the form of the answer: an admitted answer is returned, a refused one raises Rejection
with what was given."""

import asyncio
import json

import pytest

from gpal.episodic_workflow.episode_support import model_asking
from gpal.episodic_workflow.episode_support.model_asking import ModelUnavailable, Rejection, RequestRefused, ask_model, form_and_check
from llm_call_library import ModelTransportResponse
from llm_call_library.transport import REFUSED_REQUEST, ModelCallFailed


FORM = {"type": "object", "properties": {"n": {"type": "number"}}, "required": ["n"]}


class Scripted:
    """A transport that answers from a list and keeps what it was shown and the form each ask carried."""

    def __init__(self, *answers):
        self.answers, self.seen, self.forms = list(answers), [], []

    async def __call__(self, request):
        self.seen.append(request.messages[-1]["content"])
        self.forms.append(request.answer_schema)
        answer = self.answers.pop(0)
        if isinstance(answer, Exception):
            raise answer
        return ModelTransportResponse(answer, {})


@pytest.fixture
def supply(monkeypatch):
    def install(transport):
        supplies = {"model_transport": transport, "settings": {}}
        monkeypatch.setattr(model_asking, "supplied", supplies.__getitem__)
        return transport

    return install


def ask(admit, form=FORM):
    return asyncio.run(ask_model("tester", "Answer in JSON.", "What is two?", admit, form))


def positive(value):
    if not isinstance(value, dict) or value.get("n", 0) <= 0:
        raise Rejection("not_positive", "n", "n must be a positive number")
    return value["n"]


def test_admitted_answer_is_returned_after_one_ask(supply):
    transport = supply(Scripted(json.dumps({"n": 2})))
    assert ask(positive) == 2
    assert len(transport.seen) == 1


def test_each_ask_hands_its_own_form_to_the_transport_with_its_question(supply):
    transport = supply(Scripted(json.dumps({"n": 2}), json.dumps({"n": 3})))
    another = {**FORM, "properties": {"n": {"type": "integer"}}}

    ask(positive)
    ask(positive, another)

    assert transport.forms == [FORM, another]


def test_an_ask_with_no_form_is_refused_in_words_before_anything_is_asked(supply):
    transport = supply(Scripted(json.dumps({"n": 2})))
    with pytest.raises(TypeError, match="form"):
        ask(positive, form=None)
    assert transport.seen == []


def test_rejected_answer_raises_with_what_was_given_and_why_and_is_not_asked_again(supply):
    transport = supply(Scripted(json.dumps({"n": -1}), json.dumps({"n": 2})))
    with pytest.raises(Rejection) as caught:
        ask(positive)
    assert len(transport.seen) == 1
    assert caught.value.code == "not_positive" and caught.value.where == "n"
    assert "n must be a positive number" in caught.value.detail
    assert json.loads(caught.value.rejected) == {"n": -1}


def test_text_that_is_not_json_is_a_rejection_carrying_that_text(supply):
    transport = supply(Scripted("two, I think", json.dumps({"n": 2})))
    with pytest.raises(Rejection) as caught:
        ask(positive)
    assert len(transport.seen) == 1
    assert caught.value.rejected == "two, I think"


def test_unreachable_model_raises_its_own_error_not_a_rejection(supply):
    transport = supply(Scripted(ConnectionError("down"), json.dumps({"n": 2})))
    with pytest.raises(ModelUnavailable, match="down"):
        ask(positive)
    assert len(transport.seen) == 1


def test_a_request_the_service_refuses_as_wrong_is_the_askers_own_mistake_and_not_a_model_out_of_reach(supply):
    said = "HTTP 400: the schema of the answer is not one this service takes"
    refused = ModelCallFailed(said, {"model": "a-model", REFUSED_REQUEST: 400})
    unreachable = ModelCallFailed("HTTP 503", {"model": "a-model"})
    transport = supply(Scripted(refused, unreachable))

    with pytest.raises(RequestRefused, match="schema of the answer") as own_mistake:
        ask(positive)
    with pytest.raises(ModelUnavailable):
        ask(positive)

    # A run counts a ValueError a tool raises as the calling Episode's own doing, and anything else as a failure of
    # what the run is supplied: the first fails the asking Episode's run, the second stops every run.
    assert isinstance(own_mistake.value, ValueError) and not issubclass(ModelUnavailable, ValueError)
    assert len(transport.seen) == 2


def test_a_page_answered_with_403_by_a_real_http_reply_reaches_the_asker_as_a_refusal_and_the_services_own_403_stops_the_run(supply):
    """The whole way, with the real transport against a local HTTP server: on a real task a firewall in front of the
    model service answered 403 with its own page, and the run stopped because the page never reached this code."""

    import threading
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

    from gpal.episodic_workflow.episode_support.model_asking import RefusedByFirewall
    from llm_call_library.responses_transport import ResponsesTransport

    page = b"<!DOCTYPE html>\n<html><head><title>Block Page | A Laboratory</title></head><body>blocked</body></html>"
    replies = [(403, page, "text/html"), (403, json.dumps({"error": "this token may not ask"}).encode(), "application/json")]

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            self.rfile.read(int(self.headers["Content-Length"]))
            status, payload, kind = replies.pop(0)
            self.send_response(status)
            self.send_header("Content-Type", kind)
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)

        def log_message(self, *args):
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        supply(ResponsesTransport(f"http://127.0.0.1:{server.server_port}", "a-model", pause_seconds=0))
        with pytest.raises(RefusedByFirewall) as refused:
            ask(positive)
        with pytest.raises(ModelUnavailable) as unavailable:
            ask(positive)
    finally:
        server.shutdown()
        server.server_close()

    assert isinstance(refused.value, RequestRefused) and "Block Page" in str(refused.value)
    assert not isinstance(unavailable.value, RequestRefused)


# -- the form and the check, from one description --------------------------------------------------------------------

STEPS = {
    "requires": {"why": "text"},
    "choices": {
        "look": {"requires": {"command": "text"}, "may": {"seconds": "number"}},
        "note": {"requires": {"file": "text", "lines": "whole number", "sure": "yes or no", "found": "list", "by": "object"}},
        "end": {},
    },
}

# A value of each JSON schema type, as a model answering the form gives one.
OF_TYPE = {"string": "some words", "number": 1.5, "integer": 2, "boolean": True, "array": ["a"], "object": {"k": 1}}


def answer_from(form, step):
    """An answer holding exactly what ``form`` requires for ``step``: its top's required pieces and its branch's, each
    a value of the type the form gives it, read from the form alone."""

    branch = next(each for each in form["anyOf"] if each["properties"]["choice"]["enum"] == [step])
    described = {**form["properties"], **branch["properties"]}
    answer = {name: OF_TYPE[described[name]["type"]] for name in [*form["required"], *branch.get("required", [])] if name != "choice"}
    return {"choice": step, **answer}


def refused(admit, value):
    with pytest.raises(Rejection) as caught:
        admit(value)
    return caught.value


def test_an_answer_of_exactly_what_the_form_requires_for_each_choice_is_admitted():
    form, admit = form_and_check(STEPS)

    assert form["properties"]["choice"]["enum"] == list(STEPS["choices"])
    for step in STEPS["choices"]:
        answer = answer_from(form, step)
        assert admit(answer) == answer


def test_a_missing_piece_a_wrong_kind_an_unknown_choice_and_empty_text_are_each_refused_naming_where():
    form, admit = form_and_check(STEPS)
    note = answer_from(form, "note")

    missing = refused(admit, {key: value for key, value in note.items() if key != "file"})
    assert (missing.code, missing.where) == ("missing_part", "file") and '"note"' in missing.detail
    wrong = refused(admit, {**note, "lines": "seven"})
    assert (wrong.code, wrong.where) == ("malformed_part", "lines")
    assert refused(admit, {**note, "sure": 1}).where == "sure"
    unknown = refused(admit, {**note, "choice": "jump"})
    assert (unknown.code, unknown.where) == ("unknown_choice", "choice") and "look" in unknown.detail
    empty = refused(admit, {**answer_from(form, "look"), "command": "   "})
    assert (empty.code, empty.where) == ("missing_part", "command")
    assert refused(admit, {**answer_from(form, "end"), "why": ""}).where == "why"
    assert refused(admit, ["look"]).code == "not_an_object"


def test_an_optional_piece_given_is_kept_and_a_piece_not_named_for_that_choice_is_left_out():
    form, admit = form_and_check(STEPS)
    look = answer_from(form, "look")

    admitted = admit({**look, "seconds": 30, "file": "named only for note", "mood": "unnamed"})

    assert admitted == {**look, "seconds": 30}
    assert admit({**answer_from(form, "end"), "command": "ls"}) == answer_from(form, "end")


def test_a_further_check_of_the_episodes_own_can_refuse_and_can_change_the_answer():
    def inside(answer):
        if answer.get("command", "").startswith("/"):
            raise Rejection("malformed_part", "command", "the command works in the working folder")
        return {**answer, "checked": True}

    form, admit = form_and_check(STEPS, then=inside)
    look = answer_from(form, "look")

    assert admit(look) == {**look, "checked": True}
    assert refused(admit, {**look, "command": "/bin/ls"}).detail == "the command works in the working folder"


def test_the_form_made_for_what_the_refining_episodes_form_says_equals_that_form():
    from gpal.episodic_workflow.root.refine_child.task import FORM

    form, _ = form_and_check({"requires": {"why": "text"}, "choices": {"try": {"requires": {"settings": "object"}}, "test": {}}})

    assert form == FORM


def test_a_description_with_no_choice_makes_a_form_with_no_branches_and_a_check_of_its_required_pieces():
    form, admit = form_and_check({"requires": {"found": "list", "count": "whole number"}, "may": {"note": "text"}})

    assert "anyOf" not in form and set(form["required"]) == {"found", "count"}
    answer = {name: OF_TYPE[form["properties"][name]["type"]] for name in form["required"]}
    assert admit({**answer, "other": 1}) == answer
    assert refused(admit, {"found": []}).where == "count"


def test_a_description_that_cannot_be_read_is_refused_when_the_pair_is_made():
    with pytest.raises(ValueError, match="whole number"):
        form_and_check({"requires": {"count": "integer"}})
    with pytest.raises(ValueError, match="optional"):
        form_and_check({"requires": {"why": "text"}, "optional": {"note": "text"}})


# -- a piece that is one of given words ------------------------------------------------------------------------------

WORDS = ["found", "nothing_there", "not_looked", "could_not_look"]


def test_a_piece_that_is_one_of_given_words_is_admitted_with_each_and_refused_with_any_other_naming_it_and_them():
    form, admit = form_and_check({"requires": {"why": "text", "outcome": WORDS}, "may": {"line": "text"}})
    answer = {"why": "the search came back empty"}

    for word in WORDS:
        assert admit({**answer, "outcome": word}) == {**answer, "outcome": word}
    for other in ("perhaps", "Found", ["found"], 1, True):
        wrong = refused(admit, {**answer, "outcome": other})
        assert wrong.where == "outcome" and '"outcome"' in wrong.detail and all(word in wrong.detail for word in WORDS)
    missing = refused(admit, answer)
    assert (missing.code, missing.where) == ("missing_part", "outcome") and all(word in missing.detail for word in WORDS)


def test_the_form_lists_exactly_the_words_the_check_admits_for_a_piece_wherever_the_description_names_it():
    description = {
        "requires": {"why": "text", "outcome": WORDS},
        "may": {"sure": ["yes", "no"]},
        "choices": {"read": {"requires": {"lines_shown": tuple(WORDS[:3])}}, "end": {}},
    }
    form, admit = form_and_check(description)
    read = next(branch for branch in form["anyOf"] if branch["properties"]["choice"]["enum"] == ["read"])
    listed = {
        "outcome": form["properties"]["outcome"]["enum"],
        "sure": form["properties"]["sure"]["enum"],
        "lines_shown": read["properties"]["lines_shown"]["enum"],
    }
    sound = {"choice": "read", "why": "the lines are read", "outcome": WORDS[0], "sure": "yes", "lines_shown": WORDS[0]}

    assert admit(sound) == sound
    assert listed == {"outcome": WORDS, "sure": ["yes", "no"], "lines_shown": WORDS[:3]}
    for piece, words in listed.items():
        for candidate in [*WORDS, "yes", "no", "another"]:
            if candidate in words:
                assert admit({**sound, piece: candidate})[piece] == candidate
            else:
                assert refused(admit, {**sound, piece: candidate}).where == piece
    # One it may give is left out when not given, and one a step requires is asked only of that step.
    assert "sure" not in admit({key: value for key, value in sound.items() if key != "sure"})
    assert admit({"choice": "end", "why": "nothing is left", "outcome": WORDS[1]}) == {"choice": "end", "why": "nothing is left", "outcome": WORDS[1]}


@pytest.mark.parametrize("words", [[], ["found", "found"], ["found", ""], ["found", 3], {"found": {}}])
def test_words_that_cannot_be_one_of_are_refused_when_the_pair_is_made(words):
    with pytest.raises(ValueError, match="list of the words"):
        form_and_check({"requires": {"outcome": words}})


ASKING_TASK = """\
from gpal.episodic_workflow.episode_support.model_asking import Rejection, form_and_check

FORM, admit = form_and_check(STEPS)


async def go(summary, tools, children):
    try:
        chosen = await tools["ask_model"]("steps", "Answer in JSON.", "choose the next step", admit, FORM)
    except Rejection as refused:
        return {"nothing_done": True, "remark": refused.detail}
    if chosen["choice"] == "look":
        ran = await tools["run_command"](chosen["command"])
        return {"remark": ran["output"]}
    return {"remark": chosen["choice"]}
"""


def test_scripted_goes_admit_every_choice_of_a_task_that_uses_the_pair_at_the_first_try(tmp_path):
    import shutil
    from pathlib import Path

    from gpal.episodic_workflow.episode_support.scripted_goes import scripted_goes
    from method_loop.episode_folder import loaded

    folder = tmp_path / "steps"
    fixture = Path(__file__).resolve().parent / "episode_folders" / "files_with_word_by_asking"
    shutil.copytree(fixture, folder, ignore=shutil.ignore_patterns("__pycache__"))
    (folder / "task.py").write_text(ASKING_TASK.replace("form_and_check(STEPS)", f"form_and_check({STEPS!r})"), encoding="utf-8")
    message = {"settle": "which files hold the word", "for": "a test", "asked": ["containing"], "given": {"word": "x", "files": ["a.txt"]}}

    with loaded(folder) as episode:
        result = asyncio.run(scripted_goes(episode, message))

    asks = [ask for each in result["scripted"] for ask in each["asks"]]
    assert {ask["choice"] for ask in asks} == set(STEPS["choices"])
    assert all(ask["admitted"] and ask["at_try"] == 1 for ask in asks)
    assert "task.py" not in result["findings"]
