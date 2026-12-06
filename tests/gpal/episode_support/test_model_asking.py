"""ask_model asks once, with the form of the answer: an admitted answer is returned, a refused one raises Rejection
with what was given."""

import asyncio
import json

import pytest

from gpal.episodic_workflow.episode_support import model_asking
from gpal.episodic_workflow.episode_support.model_asking import ModelUnavailable, Rejection, RequestRefused, ask_model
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
