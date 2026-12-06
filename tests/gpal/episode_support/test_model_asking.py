"""ask_model asks once: an admitted answer is returned, a refused one raises Rejection with what was given."""

import asyncio
import json

import pytest

from gpal.episodic_workflow.episode_support import model_asking
from gpal.episodic_workflow.episode_support.model_asking import ModelUnavailable, Rejection, ask_model
from llm_call_library import ModelTransportResponse


class Scripted:
    """A transport that answers from a list and keeps what it was shown."""

    def __init__(self, *answers):
        self.answers, self.seen = list(answers), []

    async def __call__(self, request):
        self.seen.append(request.messages[-1]["content"])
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


def ask(admit):
    return asyncio.run(ask_model("tester", "Answer in JSON.", "What is two?", admit))


def positive(value):
    if not isinstance(value, dict) or value.get("n", 0) <= 0:
        raise Rejection("not_positive", "n", "n must be a positive number")
    return value["n"]


def test_admitted_answer_is_returned_after_one_ask(supply):
    transport = supply(Scripted(json.dumps({"n": 2})))
    assert ask(positive) == 2
    assert len(transport.seen) == 1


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
