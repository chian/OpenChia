"""The prebuilt test of whether a built Episode takes in what its parent passes it (``takes_in``).

Each folder is written into pytest's tmp_path from the files of a small Episode whose one go asks its model with the
summary it is handed written out, with the intake or the summary changed where a test needs it. No model service is
called: scripted goes answer every ask.
"""

import asyncio
import copy
import textwrap

import pytest

from gpal.episodic_workflow.episode_support import example_lookup, folder_tests
from gpal.episodic_workflow.episode_support.takes_in import pieces_for, takes_in, takes_in_made
from method_loop.episode_folder import load, release
from method_loop.episode_folder_messages import message_problems

READER, SUMMARY = "messages/read_from_parent.py", "messages/internal_summary.py"
NEED = {"name": "evidence", "what": "the passages that settle it", "for": "the answer"}
MESSAGE = {"settle": "when the count is highest", "for": "a test", "asked": ["evidence"], "given": {"needs": [NEED]}}
# Pieces of the kinds roots passed, fixed here so a test can name them; by default the test draws them from the folder.
PIECES = {
    "paper_id": "259298091",
    "known_quote": "the nightly import stopped after the schema change of 3 March, when the feeds table lost its date column",
    "search_hint": "the search tool matches whole words only, so search for one word at a time",
    "saved_results": "runs/saved/search_results_2.json",
}

TAKES_EVERY_PIECE = "ACCEPTS = {'needs': 'what must come back'}\nREQUIRED = ()\n\n\ndef read_from_parent(message):\n    return dict(message['given'])\n"
# Its own code refuses a piece it was not told of, with what it raises.
REFUSES_OTHER_PIECES = """\
ACCEPTS = {"needs": "what must come back"}
REQUIRED = ()


def read_from_parent(message):
    for piece in message["given"]:
        if piece not in ACCEPTS:
            raise ValueError(f"no piece named {piece} is known here")
    return dict(message["given"])
"""


def _reader_keeps_only(names):
    return (
        "ACCEPTS = {'needs': 'what must come back'}\nREQUIRED = ()\n\n\n"
        "def read_from_parent(message):\n"
        f"    return {{name: value for name, value in message['given'].items() if name in ['needs', *{list(names)!r}]}}\n"
    )


KEEPS_GIVEN = """\
def internal_summary(given, outcomes):
    return {"given": dict(given), "outputs": [outcome.get("answer") for outcome in outcomes]}
"""
DROPS_GIVEN = """\
def internal_summary(given, outcomes):
    return {"needs": given["needs"], "outputs": [outcome.get("answer") for outcome in outcomes]}
"""


def _summary_keeps_only(names):
    return (
        "def internal_summary(given, outcomes):\n"
        f"    return {{'given': {{name: given[name] for name in {list(names)!r} if name in given}}, 'outputs': []}}\n"
    )


FILES = {
    "goal.py": 'GOAL = "Find when the count is highest."\nRESULT = "The passages that settle it."\n',
    "episode.py": textwrap.dedent(
        """\
        from gpal.episodic_workflow.episode_support.model_asking import ask_model

        TOOLS = {"ask": ask_model}
        """
    ),
    "task.py": textwrap.dedent(
        """\
        import json

        FORM = {"type": "object", "properties": {"choice": {"type": "string", "enum": ["note"]}}, "required": ["choice"]}


        def admit(value):
            return value


        async def go(summary, tools, children):
            answer = await tools["ask"]("step", "Note what you see.", "so far: " + json.dumps(summary), admit, FORM)
            return {"answer": answer["choice"]}
        """
    ),
    "credit.py": 'MEANING = "How many goes noted something."\n\n\ndef credit(summary):\n    return float(len(summary["outputs"]))\n',
    "yield_estimator.py": textwrap.dedent(
        """\
        FORMULA = "The expected gain of the next go is the gain of the last go."
        SETTINGS = {"worth": 0.5}


        def fit(record, settings):
            if not record:
                return {"fitted": False, "expected_next_gain": None, "upper": None}
            gain = record[-1]["credit_after"] - record[-1]["credit_before"]
            return {"fitted": True, "expected_next_gain": gain, "upper": gain}


        def should_stop(fit_result, settings):
            return fit_result["expected_next_gain"] < settings["worth"]
        """
    ),
    READER: TAKES_EVERY_PIECE,
    SUMMARY: KEEPS_GIVEN,
    "messages/final_to_parent.py": textwrap.dedent(
        """\
        OFFERS = {"evidence": "what the goes noted"}


        def final_to_parent(summary, asked):
            return {"found": {piece: summary["outputs"] for piece in asked}, "not_settled": {}, "needs": []}
        """
    ),
}


def write_folder(tmp_path, changed=None, name="noter"):
    folder = tmp_path / name
    for file, text in {**FILES, **(changed or {})}.items():
        path = folder / file
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    return folder


def made_for(path, pieces=PIECES, message=MESSAGE):
    return asyncio.run(takes_in(path, message, pieces))


def test_a_folder_whose_own_code_refuses_a_piece_fails_and_says_the_piece_and_what_its_code_raised(tmp_path):
    path = write_folder(tmp_path, {READER: REFUSES_OTHER_PIECES})

    made = made_for(path)

    assert made["made"] and made["share"] == 0.0 and made["numbers"]["taken"] == 0
    lines = made["seen"][READER]
    assert len(lines) == len(PIECES)
    for name, line in zip(PIECES, lines):
        assert name in line and PIECES[name] in line and "refused" in line
        assert "ValueError" in line and "no piece named" in line
    assert all(name in made["by_file"][READER] for name in PIECES)


def test_the_check_of_a_message_takes_every_piece_the_test_sends(tmp_path):
    folder = load(write_folder(tmp_path, {READER: REFUSES_OTHER_PIECES}))
    try:
        assert message_problems(folder, {**MESSAGE, "given": {**MESSAGE["given"], **PIECES}}) == []
    finally:
        release(folder)


def test_a_folder_that_takes_a_piece_and_does_not_show_it_fails_and_says_it_was_taken(tmp_path):
    made = made_for(write_folder(tmp_path, {SUMMARY: DROPS_GIVEN}))

    assert made["share"] == 0.0 and made["numbers"]["taken"] == len(PIECES)
    assert READER not in made["by_file"]
    lines = made["seen"][SUMMARY]
    assert len(lines) == len(PIECES)
    for name, line in zip(PIECES, lines):
        assert name in line and PIECES[name] in line and "It was taken" in line and "did not hold it" in line


def test_a_folder_that_takes_and_shows_every_piece_on_the_first_go_passes_whole(tmp_path):
    made = made_for(write_folder(tmp_path))

    assert made["share"] == 1.0
    assert made["by_file"] == {} and made["seen"] == {}
    assert made["numbers"]["taken"] == made["numbers"]["shown_on_first_ask"] == made["numbers"]["pieces"]
    assert made["numbers"]["first_ask_go"] == 1


@pytest.mark.parametrize(("lost_where", "file"), [("reader", READER), ("summary", SUMMARY)])
def test_the_share_falls_with_each_piece_lost(tmp_path, lost_where, file):
    names = list(PIECES)
    shares = []
    for kept in range(len(names) + 1):
        changed = {READER: _reader_keeps_only(names[:kept])} if lost_where == "reader" else {SUMMARY: _summary_keeps_only(names[:kept])}
        made = made_for(write_folder(tmp_path, changed, name=f"noter_{kept}"))
        shares.append(made["share"])
        assert len(made["seen"].get(file, [])) == len(names) - kept
    assert shares == sorted(set(shares)) and shares[0] == 0.0 and shares[-1] == 1.0
    assert all(share == kept / len(names) for kept, share in enumerate(shares))


def test_the_share_is_the_same_whatever_order_the_pieces_are_sent_in(tmp_path):
    names = list(PIECES)
    path = write_folder(tmp_path, {READER: _reader_keeps_only(names[::2]), SUMMARY: _summary_keeps_only(names[:2])})

    forward = made_for(path, {name: PIECES[name] for name in names})
    backward = made_for(path, {name: PIECES[name] for name in reversed(names)})

    assert forward["share"] == backward["share"]
    assert {file: sorted(lines) for file, lines in forward["seen"].items()} == {file: sorted(lines) for file, lines in backward["seen"].items()}


def test_the_pieces_sent_by_default_are_drawn_from_the_folder_so_naming_them_earns_nothing(tmp_path):
    path = write_folder(tmp_path)
    drawn = pieces_for(path)
    other = pieces_for(write_folder(tmp_path, {SUMMARY: DROPS_GIVEN}, name="other"))

    made = asyncio.run(takes_in(path, MESSAGE))
    assert made["numbers"]["pieces"] == len(drawn) == len(PIECES)
    assert set(drawn).isdisjoint(other) and set(drawn.values()).isdisjoint(other.values())
    # A folder that writes the pieces it was sent into its own files is sent others.
    listed = "".join(f"    {name!r}: {value!r},\n" for name, value in drawn.items())
    (path / READER).write_text(TAKES_EVERY_PIECE.replace("'needs': 'what must come back'", f"'needs': 'what must come back',\n{listed}"), encoding="utf-8")
    assert set(pieces_for(path)).isdisjoint(drawn) and set(pieces_for(path).values()).isdisjoint(drawn.values())


def test_a_piece_the_message_already_gives_is_not_sent(tmp_path):
    given = {**MESSAGE["given"], "paper_id": PIECES["paper_id"]}

    made = made_for(write_folder(tmp_path), message={**MESSAGE, "given": given})

    assert made["numbers"]["pieces"] == len(PIECES) - 1


def test_the_entry_has_the_form_of_a_prebuilt_test(tmp_path):
    path = write_folder(tmp_path, {READER: REFUSES_OTHER_PIECES})
    made = made_for(path)

    assert set(made) == {"level", "made", "kept", "needs", "share", "by_file", "numbers", "seen"}
    folder = load(path)
    try:
        share, by_file, numbers, seen = takes_in_made(folder, MESSAGE, PIECES)
    finally:
        release(folder)
    assert (share, by_file, numbers, seen) == (made["share"], made["by_file"], made["numbers"], made["seen"])


def test_the_test_changes_no_other_prebuilt_tests_result_for_the_same_folder(tmp_path):
    path = write_folder(tmp_path, {SUMMARY: DROPS_GIVEN})
    message = copy.deepcopy(MESSAGE)
    sent = copy.deepcopy(message)
    files = {file: (path / file).read_text(encoding="utf-8") for file in FILES}
    others = [name for name in folder_tests.TESTS if name != "takes_in_what_it_is_handed"]

    before = asyncio.run(folder_tests.tests_after_change(path, message, None))
    made_for(path, message=message)
    after = asyncio.run(folder_tests.tests_after_change(path, message, None))

    assert message == sent
    assert files == {file: (path / file).read_text(encoding="utf-8") for file in FILES}
    assert {name: after["results"][name]["share"] for name in others if name in after["results"]} == {
        name: before["results"][name]["share"] for name in others if name in before["results"]
    }


def test_the_tables_entry_is_what_the_test_gives_of_the_folder(tmp_path):
    path = write_folder(tmp_path, {SUMMARY: DROPS_GIVEN})

    entry = asyncio.run(folder_tests.tests_after_change(path, MESSAGE, None))["results"]["takes_in_what_it_is_handed"]
    made = asyncio.run(takes_in(path, MESSAGE))

    assert entry["made"] and entry["level"] == made["level"] and entry["share"] == made["share"]
    assert entry["by_file"] == made["by_file"]


@pytest.mark.parametrize(
    ("folder", "message"),
    [
        ("why_jobs_fail", {"settle": "why the nightly import jobs fail", "for": "fixing them", "asked": ["cause"], "given": {"folders": ["jobs", "old_jobs"]}}),
        ("why_jobs_fail/failure_in_logs", {"settle": "which lines of the logs in jobs say why", "for": "choosing where to look next", "asked": ["cause"], "given": {"folder": "jobs"}}),
    ],
)
def test_the_example_episodes_take_in_and_show_every_piece_they_were_not_told_of(folder, message):
    made = asyncio.run(takes_in(example_lookup.EXAMPLES / folder, message))

    assert made["made"] and made["share"] == 1.0, made["seen"]
