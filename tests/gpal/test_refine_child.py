"""The refining Episode: it tunes the settings of a built Episode's stop rule by replaying its record, and tests it.

The tuned Episode is a small folder the tests write: its rule expects (gained + hoped) / (goes + 1) of the next go
and stops below stop_below, and its credit follows the record real runs left (6.57 in the first go, then a wobble
around 7), so under its own settings it would run to go 23. The refining Episode is run as a run runs it, with the
library's own replay and file tools; only the model service is scripted. Its outcomes, credits and the tuned
Episode's runs are read from the events of that run.
"""

from __future__ import annotations

import asyncio
import copy
import json
import textwrap
from pathlib import Path

import pytest

import gpal.episodic_workflow.root as root_package
from gpal.episodic_workflow.episode_support.outcome_words import COULD_NOT_LOOK, NOT_LOOKED, NOTHING_THERE
from gpal.episodic_workflow.episode_support.episode_folder_checks import estimator_behaviour
from llm_call_library.transport import ModelTransportResponse
from method_loop.episode_folder import SETTINGS_FILE, load, loaded, problems
from method_loop.episode_folder_run import run_episode

REFINE = Path(root_package.__file__).parent / "refine_child"

# What the tuned Episode finds about its task, in every go's outcome: none of it may reach the model or the report.
FINDING = "the held-out error is 0.142 FINDING-MARK"

CREDITS = [0.0, 6.57, 7.15, 6.55, 7.20, 6.65]
OWN = {"hoped": 1.5, "stop_below": 0.35}

CHILD_PARTS = {
    "goal.py": """
        GOAL = "A tuned Episode."
        RESULT = "What it found."
    """,
    "task.py": """
        import asyncio

        PAUSE = {pause}

        async def go(summary, tools, children):
            {raises}
            await asyncio.sleep(PAUSE)
            return {{"found": {finding!r}}}
    """,
    "credit.py": """
        MEANING = "The credit real runs left, go by go."
        CREDITS = {credits!r}

        def credit(summary):
            return CREDITS[min(len(summary["outcomes"]), len(CREDITS) - 1)]
    """,
    "yield_estimator.py": """
        FORMULA = "expected_next_gain = (gained since the start + hoped) / (goes + 1); stop below stop_below."
        SETTINGS = {settings!r}

        def fit(record, settings):
            gained = record[-1]["credit_after"] - record[0]["credit_before"]
            expected = (gained + settings["hoped"]) / (len(record) + 1)
            return {{"fitted": True, "expected_next_gain": expected, "upper": expected}}

        def should_stop(fit_result, settings):
            return fit_result["expected_next_gain"] < settings["stop_below"]
    """,
    "messages/read_from_parent.py": """
        ACCEPTS = {"number": "a number"}
        REQUIRED = ()

        def read_from_parent(message):
            return dict(message["given"])
    """,
    "messages/internal_summary.py": """
        def internal_summary(given, outcomes):
            return {"given": given, "outcomes": outcomes}
    """,
    "messages/final_to_parent.py": """
        OFFERS = {"count": "how many goes it made"}

        def final_to_parent(summary, asked):
            needs = [{"what": "a larger sample", "why": "every go found the same"}]
            return {"found": {piece: len(summary["outcomes"]) for piece in asked}, "not_settled": {}, "needs": needs}
    """,
    "episode.py": "TOOLS = {}\n",
}

CHILD_MESSAGE = {"settle": "a test question", "for": "a test", "asked": ["count"], "given": {"number": 1}}


def write_child(at: Path, credits=CREDITS, settings=OWN, pause=0.0, raises=False) -> Path:
    filled = {
        "credits": credits,
        "settings": settings,
        "pause": pause,
        "finding": FINDING,
        "raises": 'raise RuntimeError("the tool it needs is not there")' if raises else "pass",
    }
    for file, source in CHILD_PARTS.items():
        target = at / file
        target.parent.mkdir(parents=True, exist_ok=True)
        text = textwrap.dedent(source).lstrip()
        target.write_text(text.format(**filled) if file in ("task.py", "credit.py", "yield_estimator.py") else text, encoding="utf-8")
    return at


def last_run(credits=CREDITS, settings=OWN) -> dict:
    """A run of the tuned Episode as children.last_run gives it: cut before its own rule stopped it."""

    goes = [
        {
            "go": number,
            "outcome": {"found": FINDING},
            "calls": [],
            "seconds": 10.0,
            "credit_before": before,
            "credit_after": after,
            "fit": {"fitted": True, "expected_next_gain": (after - credits[0] + settings["hoped"]) / (number + 1)},
            "stop": False,
        }
        for number, (before, after) in enumerate(zip(credits, credits[1:]), start=1)
    ]
    return {"run": "earlier", "folder": "hash", "message": CHILD_MESSAGE, "settings": dict(settings), "goes": goes}


def _try(**settings):
    return {"choice": "try", "settings": settings}


TEST = {"choice": "test"}


class Scripted:
    """The model service: each ask is answered with the next reply, and the last reply again once they run out."""

    def __init__(self, replies):
        self.replies = list(replies)
        self.shown: list[str] = []

    async def __call__(self, request):
        self.shown.append(request.messages[-1]["content"])
        reply = self.replies.pop(0) if len(self.replies) > 1 else self.replies[0]
        return ModelTransportResponse(text=json.dumps(reply), route={"model": "scripted"})


class Refining:
    """One run of the refining Episode on a tuned Episode the test wrote, with its events."""

    def __init__(self, tmp_path: Path, monkeypatch, child: Path, run: dict | None = None, test_seconds=None, **given):
        self.child, self.tmp_path = child, tmp_path
        self.folder = load(REFINE)
        if test_seconds is not None:
            monkeypatch.setattr(self.folder.parts["task"], "TEST_SECONDS", test_seconds)
        given = {"episode": "tuned", "folder": str(child), "message": CHILD_MESSAGE, **given}
        if run is not None:
            # The message says where the run is kept, never the run; here the record's reader hands back this run.
            given["run"] = {"record": str(tmp_path / "record.jsonl"), "run": run["run"]}
            kept = {"settings": run["settings"], "goes": run["goes"]}
            monkeypatch.setattr(self.folder.parts["read_from_parent"], "recorded_run", lambda record, wanted: copy.deepcopy(kept))
        offers = self.folder.parts["final_to_parent"].OFFERS
        self.message = {"settle": "tune its stop rule", "for": "its next run", "asked": list(offers), "given": given}
        self.events: list[dict] = []

    def run(self, replies) -> dict:
        working = self.tmp_path / "working"
        working.mkdir(exist_ok=True)
        self.model = Scripted(replies)
        supplies = {
            "model_transport": self.model,
            "settings": {},
            "terminal": {"backend": "local", "cwd": str(working)},
            "state_dir": str(self.tmp_path / "state"),
        }
        self.result = asyncio.run(
            run_episode(self.folder, self.message, supplies=supplies, work_dir=self.tmp_path / "runs", on_event=self.events.append)
        )
        return self.result

    def of(self, event, episode=None):
        episode = episode or self.folder.name
        return [entry for entry in self.events if entry["event"] == event and entry["episode"] == episode]

    @property
    def outcomes(self):
        return [entry["outcome"] for entry in self.of("go")]

    @property
    def credits(self):
        return [entry["credit_after"] for entry in self.of("credit")]

    def summary(self):
        parts = self.folder.parts
        return parts["internal_summary"].internal_summary(parts["read_from_parent"].read_from_parent(self.message), self.outcomes)


@pytest.fixture
def child(tmp_path):
    return write_child(tmp_path / "tuned")


def settings_file(child: Path):
    file = child / SETTINGS_FILE
    return json.loads(file.read_text(encoding="utf-8")) if file.is_file() else None


def test_the_folder_loads_with_no_problem():
    assert problems(REFINE) == []


def test_a_try_that_improves_raises_the_credit_and_writes_only_the_changed_keys_which_the_episode_then_runs_under(
    tmp_path, monkeypatch, child
):
    refining = Refining(tmp_path, monkeypatch, child, run=last_run())
    refining.run([_try(stop_below=2.5), _try(stop_below=2.4)])

    first = refining.outcomes[0]
    assert first["taken"] and refining.credits[0] > refining.of("credit")[0]["credit_before"]
    assert settings_file(child) == {"stop_below": 2.5}
    with loaded(child) as tuned:
        assert tuned.settings == {**OWN, "stop_below": 2.5}
    assert all(not outcome["taken"] for outcome in refining.outcomes[1:])


def test_an_answer_with_no_sentence_on_why_is_taken_and_one_given_unasked_is_taken_the_same(tmp_path, monkeypatch, child):
    for each in ("plain", "unasked"):
        (tmp_path / each).mkdir()
    plain = Refining(tmp_path / "plain", monkeypatch, child, run=last_run())
    plain.run([{"choice": "try", "settings": {"stop_below": 2.5}}])
    written = settings_file(child)
    (child / SETTINGS_FILE).unlink()
    unasked = Refining(tmp_path / "unasked", monkeypatch, child, run=last_run())
    unasked.run([{"choice": "try", "why": "the credit stopped coming", "settings": {"stop_below": 2.5}}])

    assert "why" not in plain.folder.parts["task"].FORM["properties"]
    assert plain.outcomes[0]["taken"] and written == settings_file(child) == {"stop_below": 2.5}
    # The piece given unasked is left out: the go is the one an answer without it makes.
    assert unasked.outcomes[0] == plain.outcomes[0] and unasked.credits[0] == plain.credits[0]


def test_a_try_that_stops_while_gaining_one_refused_and_one_no_better_are_not_taken_and_write_nothing(tmp_path, monkeypatch, child):
    refining = Refining(tmp_path, monkeypatch, child, run=last_run())
    refining.run([_try(stop_below=5.0), _try(no_such_setting=1.0), _try(stop_below=OWN["stop_below"])])

    early, refused, same = refining.outcomes[:3]
    assert not early["taken"] and early["replay"]["stops_while_gaining"]
    assert refused["nothing_done"] and refused["replay"] is None and "no_such_setting" in refused["not_taken"]
    assert not same["taken"] and same["replay"]["score"] == early["bar"]["score"]
    assert not any(outcome.get("taken") for outcome in refining.outcomes)
    assert settings_file(child) is None and set(refining.credits) == {0.0}


def test_a_second_try_builds_on_the_best_taken_so_far(tmp_path, monkeypatch, child):
    refining = Refining(tmp_path, monkeypatch, child, run=last_run())
    refining.run([_try(stop_below=1.5), _try(hoped=0.2), _try(hoped=0.2)])

    first, second = refining.outcomes[:2]
    assert first["taken"] and second["taken"]
    assert second["replay"]["settings"] == {"hoped": 0.2, "stop_below": 1.5}
    assert settings_file(child) == {"hoped": 0.2, "stop_below": 1.5}
    assert refining.credits[1] > refining.credits[0]


def test_with_no_record_a_try_does_nothing_and_a_test_run_given_its_time_becomes_the_record(tmp_path, monkeypatch, child):
    refining = Refining(tmp_path, monkeypatch, child)
    refining.run([_try(stop_below=2.5), TEST, _try(stop_below=2.5)])

    nothing, test = refining.outcomes[:2]
    assert nothing["nothing_done"] and nothing.get("replay") is None
    commission = refining.of("commission")[0]["commission"][0]
    assert commission["seconds"] == refining.folder.parts["task"].TEST_SECONDS and commission["child"] == "tuned"
    child_credits = [(entry["go"], entry["credit_after"]) for entry in refining.of("credit", f"{refining.folder.name}/tuned")]
    record = refining.summary()["record"]
    assert [(go["go"], go["credit_after"]) for go in record["goes"]] == child_credits
    assert record["settings"] == OWN and record["from"] == 2
    assert refining.outcomes[2]["taken"] and refining.outcomes[2]["on_record"] == 2


def test_a_test_run_ended_by_the_time_given_is_said_so_and_one_that_earned_nothing_is_reported(tmp_path, monkeypatch):
    idle = write_child(tmp_path / "tuned", credits=[0.0], settings={"hoped": 1.5, "stop_below": 0.01}, pause=0.7)
    refining = Refining(tmp_path, monkeypatch, idle, test_seconds=2.0)
    result = refining.run([TEST, _try(stop_below=0.01)])

    test = refining.summary()["tests"][0]
    assert test["ended_by"] == "time_given"
    assert [go["go"] for go in test["goes"]] == [entry["go"] for entry in refining.of("go", f"{refining.folder.name}/tuned")]
    about = result["report"]["found"]["about_the_episode"]
    assert any("earned no credit" in each["what"] for each in about)


def test_a_test_run_of_an_episode_that_fails_is_reported_under_about_the_episode(tmp_path, monkeypatch):
    broken = write_child(tmp_path / "tuned", raises=True)
    refining = Refining(tmp_path, monkeypatch, broken)
    result = refining.run([TEST])

    failed = [entry for entry in refining.of("failed", f"{refining.folder.name}/tuned")]
    about = result["report"]["found"]["about_the_episode"]
    assert failed and any(each["what"].startswith("the Episode is broken") and failed[0]["failed"] in each["evidence"] for each in about)
    # With no run to replay and its test run failed, the tuning itself was not looked at, and the report says so.
    assert result["report"]["not_settled"]["settings"].startswith(NOT_LOOKED)


def test_the_report_says_what_changed_and_what_that_does_to_the_run_and_nothing_the_episode_found_about_its_task(tmp_path, monkeypatch, child):
    refining = Refining(tmp_path, monkeypatch, child, run=last_run())
    report = refining.run([_try(stop_below=2.5), _try(stop_below=2.4)])["report"]

    offers = refining.folder.parts["final_to_parent"].OFFERS
    assert set(report["found"]) | set(report["not_settled"]) == set(offers) == {"settings", "about_the_episode"}
    settings = report["found"]["settings"]
    assert settings["changed"] == {"stop_below": [OWN["stop_below"], 2.5]} and set(settings) == {"changed", "effect"}
    # The effect is said by code from the replay: where its rule now ends the run, and where it did.
    standing = refining.summary()["standing"]
    assert f"at go {standing['best_stops_at']} in place of at go {standing['began_from_stops_at']}" in settings["effect"]
    assert standing["best_stops_at"] < standing["began_from_stops_at"]
    # The replay table and the test runs stay with the refining Episode, and so does what the tuned Episode found.
    assert "FINDING-MARK" not in json.dumps(report) and not any("FINDING-MARK" in shown for shown in refining.model.shown)


def test_a_tuning_that_found_nothing_better_reports_one_word_however_many_settings_it_tried(tmp_path, monkeypatch, child):
    for place in ("few", "many"):
        (tmp_path / place).mkdir()
    few = Refining(tmp_path / "few", monkeypatch, child, run=last_run()).run([_try(stop_below=5.0)] * 3)["report"]
    many_tries = [_try(stop_below=5.0 + step / 10) for step in range(12)]
    many = Refining(tmp_path / "many", monkeypatch, child, run=last_run()).run(many_tries)["report"]

    assert few["found"]["settings"] == many["found"]["settings"] == NOTHING_THERE
    assert few == many
    # What would change the root's choice is said: no setting mends it, so the formula would have to be revised.
    assert any("formula" in each["what"] for each in few["found"]["about_the_episode"])


def test_a_run_that_earned_nothing_is_said_so_since_no_setting_of_its_stop_rule_can_help(tmp_path, monkeypatch, child):
    refining = Refining(tmp_path, monkeypatch, child, run=last_run(credits=[0.0, 0.0, 0.0, 0.0]))
    report = refining.run([_try(stop_below=2.5)])["report"]

    assert any("earned no credit in the run replayed" in each["what"] for each in report["found"]["about_the_episode"])


def test_a_record_that_cannot_be_read_comes_back_as_could_not_look_with_what_the_failure_said(tmp_path, monkeypatch, child):
    refining = Refining(tmp_path, monkeypatch, child)
    missing = tmp_path / "nowhere" / "record.jsonl"
    refining.message["given"]["run"] = {"record": str(missing), "run": "earlier"}
    # The Episode's stop rule ends a tuning with nothing to replay; its report is made from where it stands.
    parts = refining.folder.parts
    summary = parts["internal_summary"].internal_summary(parts["read_from_parent"].read_from_parent(refining.message), [])
    report = parts["final_to_parent"].final_to_parent(summary, list(parts["final_to_parent"].OFFERS))

    said = report["not_settled"]["settings"]
    assert said.startswith(COULD_NOT_LOOK) and "record.jsonl" in said
    assert report["found"]["about_the_episode"] == NOTHING_THERE


# -- the yield estimator -----------------------------------------------------------------------------------------


def _record(gains, nothing_done=()):
    record, credit = [], 0.0
    for go, gain in enumerate(gains, start=1):
        outcome = {"did": "try", "nothing_done": True} if go in nothing_done else {"did": "try"}
        record.append({"go": go, "credit_before": credit, "credit_after": credit + gain, "outcome": outcome})
        credit += gain
    return record


def _stops_at(record):
    estimator = load(REFINE).parts["yield_estimator"]
    for count in range(1, len(record) + 1):
        fitted = estimator.fit(record[:count], estimator.SETTINGS)
        if fitted["fitted"] and estimator.should_stop(fitted, estimator.SETTINGS):
            return count
    return None


def test_the_stop_rule_ends_the_tuning_soon_after_most_is_gained_later_when_nothing_ever_is_and_at_once_when_all_is():
    took_most = _stops_at(_record([0.8] + [0.0] * 30))
    never = _stops_at(_record([0.0] * 30))
    took_all = _stops_at(_record([1.0] + [0.0] * 30))

    assert took_all == 1
    assert took_most is not None and never is not None and 1 < took_most
    assert _stops_at(_record([0.0] * 30, nothing_done=range(1, 31))) is None
    with_nothing_done = _record([0.8, 0.0, 0.0, 0.0] + [0.0] * 30, nothing_done=(2, 3, 4))
    assert _stops_at(with_nothing_done) == took_most + 3


def test_the_stop_rule_passes_the_before_flight_check_of_an_estimator():
    checked = estimator_behaviour(
        REFINE,
        {
            "credit_still_coming": [_record([0.3, 0.2, 0.1])],
            "nothing_coming": [_record([0.8] + [0.0] * 9), _record([0.0] * 10)],
            "nothing_earned_yet": [_record([0.0] * 3, nothing_done=(1, 2, 3))],
        },
    )

    assert checked["passed"], checked["reason"]
