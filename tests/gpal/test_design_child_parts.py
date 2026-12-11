"""What the designing Episode is sent at a go with one part of its folder open: a checklist of the parts and one part
in full, with the words that part needs.

A go's request held every file whole, every grader's question and every section of the words, about 170,000
characters at go 30 of a real run, most of it about parts the go was not working on. The contracts, each on a summary
made by real goes of the designing Episode (as ``test_design_child`` makes them) and on its words: every file of
the folder written stands whole with its lines' numbers, once, whichever part is open, the part open's with it and
the others in a section of their own, and a patch to one shows in the next view; the folder's other files and the
example files kept stand before the part open, what was asked after what was tried, and the checklist last; every part has one line, which says
where a file of it does not parse; what the parent asked and needs back and what was tried stand whichever part
is open; a test's sentences about the open part's file stand whole, and of another part only the test's name, in that
part's line (and what the test saw there stands under its sentence with the open part); the questions answered against the open part stand with their quotes and why, those answered its way
only as a count; an example's file read stands with the part it is like; the words cut into pieces join back into
the words as they are, each piece goes always, with a part or under a condition, and together they cover the whole,
so the words with any part open are fewer than the words whole; the view and words a real ask sends are those of the
part the answer before named, and an "open" that names no part has its step carried out, opens what an answer
naming no part would (the part the step worked on, else the part open before) and is said in one line of the next
view.

Every example's file read stands in the view once, whichever part is open: in a real round the view showed an
example's file only while the part it is like was open, and a designing Episode read two such files six times each in
19 goes, writing nothing. The folder's own files once stood only with their part open, and three live runs read two
of them in turn, one 35 times, until their stop rule ended them. Each part's line opens with a marker code works out: it changes when the part's file is
written, and the number of things it says are to address is the number the part, open, lists against it.
"""

from __future__ import annotations

import ast
import copy
import json
import re

import pytest

from gpal.episodic_workflow.episode_support import example_lookup
from gpal.episodic_workflow.root.design_child import task as design_task
from gpal.episodic_workflow.root.design_child import task_parts
from gpal.episodic_workflow.root.design_child.messages.internal_summary import LEFT_OUT_GOES, source_folder
from gpal.episodic_workflow.root.design_child.messages.internal_summary_parts import (
    EXAMPLES_READ,
    FOLDER_PARTS,
    NOT_A_PART,
    OPEN,
    OPEN_PART,
    WHOLE,
    example_part,
    kept,
    opened,
    part_of,
)
from method_loop.episode_folder import PARTS, PARTS_FOR_CHILDREN
from tests.gpal.test_design_child import ALL_MET, TINY, checklist_lines, design, designing, section_at, shown_section  # noqa: F401

# Two elements answered against the folder, so that there are questions met and questions not met.
VERDICTS = {**ALL_MET, "goal": "not_met", "credit": "not_met"}
LISTING = {"choice": "read", "file": "notes/listing.txt", "where": "working_folder"}
EXAMPLE_CREDIT = "why_jobs_fail/failure_in_logs/credit.py"
EXAMPLE_GOAL = "why_jobs_fail/failure_in_logs/goal.py"
# What a lookup is asked about: words that rank the library's worked child first, and words that rank its parent first.
LIKE_THE_CHILD = "search the log lines that say why a job failed in one folder"
LIKE_THE_PARENT = "a parent that sends a child to several folders, why jobs fail"
# The heading of the section that holds the example files the part open does not show.
EXAMPLES_KEPT = "EXAMPLE FILES YOU HAVE READ"
# The heading of the section that holds the folder's files the part open does not show.
OTHER_FILES = "THE OTHER FILES OF THE FOLDER"


def _sent(summary: dict, part: str) -> tuple[str, str]:
    """The words and the view a go with ``part`` open is sent: what the task's go hands ask_model, on the summary
    with that part open."""

    shown = design_task._as_shown({**summary, OPEN_PART: part})
    given = shown["given"]
    view = design_task._shown(shown, design_task._folder(given), source_folder(given))
    return task_parts.instructions(design_task._choosing(), shown, part), view


@pytest.fixture
def worked(designing):
    """A folder written whole, then a read of the working folder, of an example's file and of one of its own files,
    and a search: the summary a go after them is made on."""

    designing.write_all(TINY, VERDICTS)
    for answer in (
        LISTING,
        {"choice": "read", "file": EXAMPLE_CREDIT, "where": "examples"},
        {"choice": "read", "file": "goal.py"},
        {"choice": "search", "pattern": "error", "where": "working_folder"},
    ):
        designing.go(answer, VERDICTS)
    return designing


def _checklist_line(view: str, part: str) -> list[str]:
    return checklist_lines(shown_section(view, "THE PARTS OF THE FOLDER"), part)


def _open_block(view: str) -> str:
    """The part open alone, with all that stands in it."""

    return shown_section(view, "THE PART OPEN:")


def test_every_file_of_the_contract_stands_in_exactly_one_part():
    for file in PARTS:
        assert [part for part, files in FOLDER_PARTS.items() if file in files] == [part_of(file)]


def test_every_file_of_the_folder_written_stands_whole_and_once_with_line_numbers_whichever_part_is_open(worked):
    summary = worked.summary()
    for part in FOLDER_PARTS:
        _, view = _sent(summary, part)
        for file, text in TINY.items():
            assert view.count(task_parts.numbered(text)) == 1, (part, file)
            # Its own part shows it with the part open; any other part's, among the folder's other files.
            shown_with = _open_block(view) if part_of(file) == part else shown_section(view, OTHER_FILES)
            assert task_parts.numbered(text) in shown_with, (part, file)


def test_the_files_stand_before_the_part_open_and_what_was_asked_and_the_checklist_after_what_was_tried(worked):
    """The long material first and what the next choice turns on last: laid out so, three live runs on real design
    requests had the folder whole sooner and made half as many reads and searches as with the checklist and what was
    asked first."""

    summary = worked.summary()
    for part in FOLDER_PARTS:
        _, view = _sent(summary, part)
        opened = section_at(view, "THE PART OPEN:")
        others = [text for file, text in TINY.items() if part_of(file) != part]
        examples = [found.start() for found in re.finditer(r"^----- the example's ", view, flags=re.M)]
        assert others and all(view.index(task_parts.numbered(text)) < opened for text in others), part
        # The example's credit.py, read, stands among the example files kept whenever the credit is not open.
        assert (part == part_of("credit.py") or examples) and all(start < opened for start in examples), part
        assert section_at(view, "WHAT YOU HAVE TRIED") < section_at(view, "WHAT YOUR PARENT ASKED OF THIS DESIGN"), part
        assert view.endswith(shown_section(view, "THE PARTS OF THE FOLDER")), part


def test_after_a_patch_to_a_file_of_a_part_not_open_the_next_view_shows_its_new_text(worked):
    said, saying = "How many outputs were read.", "How many outputs were read, so far."
    old, new = TINY["credit.py"], TINY["credit.py"].replace(said, saying)
    worked.go({"choice": "patch", "file": "credit.py", "old": said, "new": saying, OPEN: "goal"}, VERDICTS)
    worked.go(LISTING, VERDICTS)
    view = worked.shown()

    assert worked.summary()[OPEN_PART] == "goal" != part_of("credit.py")
    assert view.count(task_parts.numbered(new)) == 1 and task_parts.numbered(old) not in view


def test_every_part_has_one_line_and_a_file_that_does_not_parse_says_where_in_it_whichever_part_is_open(worked):
    broken = "GOAL = (\n    'unclosed'\n"
    worked.go({"choice": "write", "file": "goal.py", "text": broken}, VERDICTS)
    summary = worked.summary()
    try:
        ast.parse(broken)
    except SyntaxError as error:
        where = f"at line {error.lineno}"
    for part in FOLDER_PARTS:
        _, view = _sent(summary, part)
        for other in FOLDER_PARTS:
            assert len(_checklist_line(view, other)) == 1, (part, other)
        assert where in _checklist_line(view, "goal")[0], part


def test_what_the_parent_asked_and_needs_back_and_what_was_tried_stand_whichever_part_is_open(worked):
    summary = worked.summary()
    tried = design_task._tried_block(summary, set()).splitlines()
    entries = [line.split(";", 1)[0] for line in tried if line.startswith("- ")]
    assert entries
    for part in FOLDER_PARTS:
        _, view = _sent(summary, part)
        assert worked.message["settle"] in view and worked.message["for"] in view
        for need in summary["given"]["needs"]:
            assert need["name"] in view and need["what"] in view
        assert all(entry in view for entry in entries), part


def test_a_tests_sentences_stand_whole_for_the_open_parts_file_and_only_by_its_name_for_another(worked):
    summary = worked.summary()
    results = summary["tests"]["results"]
    said = [
        (name, file, sentence)
        for name, entry in results.items()
        if entry.get("made") or entry.get("kept")
        for file, sentence in (entry.get("by_file") or {}).items()
        if file in PARTS
    ]
    # A sentence said of one file only belongs to one part.
    files_saying: dict[str, set[str]] = {}
    for _, file, sentence in said:
        files_saying.setdefault(sentence, set()).add(file)
    said = [(name, file, sentence) for name, file, sentence in said if files_saying[sentence] == {file}]
    assert said
    for name, file, sentence in said:
        # What the test saw there, when it says, stands under its sentence.
        seen = (results[name].get("seen") or {}).get(file) or []
        _, opened_view = _sent(summary, part_of(file))
        assert sentence in _open_block(opened_view)
        assert all(f"    {line}" in _open_block(opened_view) for line in seen)
        other = next(part for part in FOLDER_PARTS if part not in (part_of(file), WHOLE))
        _, other_view = _sent(summary, other)
        assert sentence not in other_view and not any(f"    {line}" in other_view for line in seen if len(line) > 20)
        assert name in _checklist_line(other_view, part_of(file))[0]


def test_questions_answered_against_the_open_part_stand_with_quote_and_why_and_those_met_only_as_a_count(worked):
    summary = worked.summary()
    against_somewhere = False
    for part in (part for part in FOLDER_PARTS if part != WHOLE):
        files = FOLDER_PARTS[part]
        _, view = _sent(summary, part)
        block = _open_block(view)
        for element, sheet in summary["sheets"].items():
            mine = [each for each in sheet["questions"] if each["about"] in files]
            if not mine:
                continue
            met = sum(each["counts"] for each in mine)
            assert f"{element}: {met} of {len(mine)} of its questions on it answered its way" in block
            for each in mine:
                if each["counts"]:
                    assert each["question"] not in view
                else:
                    against_somewhere = True
                    assert task_parts.against_lines(each) in block
                    assert each["why"] in block and (each["quote"] is None or each["quote"] in block)
        # The questions answered against another part's files are not shown with this one.
        for element, sheet in summary["sheets"].items():
            for each in sheet["questions"]:
                if not each["counts"] and part_of(each["about"]) != part:
                    assert task_parts.against_lines(each) not in view
    assert against_somewhere


def test_an_examples_file_read_stands_with_the_part_it_is_like_and_its_line_names_it_elsewhere(worked):
    summary = worked.summary()
    read = kept(worked.outcomes)[EXAMPLES_READ][EXAMPLE_CREDIT]
    text = read[-1]["text"]
    _, with_credit = _sent(summary, "credit")
    _, with_goal = _sent(summary, "goal")

    assert text in _open_block(with_credit)
    # With another part open it stands among the example files kept, not with that part.
    assert text not in _open_block(with_goal) and text in shown_section(with_goal, "THE " + EXAMPLES_KEPT)
    assert EXAMPLE_CREDIT in _checklist_line(with_goal, "credit")[0]
    # The read is still in the list of what was tried, with what came of it.
    assert f"read {EXAMPLE_CREDIT} among the examples" in with_goal


def test_every_example_file_read_stands_once_in_the_view_whichever_part_is_open(worked):
    worked.go({"choice": "read", "file": EXAMPLE_GOAL, "where": "examples"}, VERDICTS)
    worked.go(LISTING, VERDICTS)
    summary = worked.summary()
    texts = {path: kept(worked.outcomes)[EXAMPLES_READ][path][-1]["text"] for path in (EXAMPLE_CREDIT, EXAMPLE_GOAL)}
    assert part_of("credit.py") != part_of("goal.py")

    for part in FOLDER_PARTS:
        _, view = _sent(summary, part)
        for path, text in texts.items():
            assert view.count(text) == 1, (part, path)


def _own_texts(first: dict) -> dict[str, str]:
    """The files of a lookup's first example that are its own, each with its text as a read shows it: those its
    lookup lists, less those of a registered example whose folder lies inside its own."""

    place = example_lookup.EXAMPLES
    cards = json.loads((place / example_lookup.INDEX).read_text(encoding="utf-8"))["examples"]
    folder = example_lookup.folder_of(first, place)
    nested = [example_lookup.folder_of(card, place) for card in cards if folder in example_lookup.folder_of(card, place).parents]
    own = [file for file in first["files"] if not any(inside in (place / file).parents for inside in nested)]
    return {file: task_parts.numbered((place / file).read_text(encoding="utf-8")) for file in own}


def _said_of(line: str, path: str) -> str | None:
    """What a part's line says of an example's file, by the clause that names it: "read" or "brought by a lookup";
    None when no clause names it."""

    for clause in line.split("the example's ")[1:]:
        clause = clause.rstrip("; .")
        for said in ("read", "brought by a lookup"):
            if clause.endswith(f" {said}") and path in clause.removesuffix(f" {said}").split(", "):
                return said
    return None


@pytest.mark.parametrize("about", [LIKE_THE_CHILD, LIKE_THE_PARENT])
def test_after_a_lookup_every_own_file_of_its_first_example_stands_whole_once_whichever_part_is_open(designing, about):
    designing.write_all(TINY, VERDICTS)
    outcome = designing.go({"choice": "lookup", "about": about}, VERDICTS)
    designing.go(LISTING, VERDICTS)
    first = outcome["found"]["examples"][0]
    texts = _own_texts(first)
    summary = designing.summary()

    # The parent's own files only: those of the Episode nested in it stay a read away.
    assert texts and (len(texts) < len(first["files"])) == (about == LIKE_THE_PARENT)
    for part in FOLDER_PARTS:
        _, view = _sent(summary, part)
        for path, text in texts.items():
            assert view.count(text) == 1, (part, path)
    # Each stands with the part it is like, and its part's line says a lookup brought it, not that it was read.
    for path, text in texts.items():
        like = example_part(path)
        if like is not None:
            _, view = _sent(summary, like)
            assert text in _open_block(view) and f"THE EXAMPLE'S {path}, as a lookup brought it" in view
            assert _said_of(_checklist_line(view, like)[0], path) == "brought by a lookup"
    # The other examples that came back are named with their files, none of them brought.
    for other in outcome["found"]["examples"][1:]:
        assert example_lookup.TEXTS not in other


def test_a_file_a_lookup_brought_and_a_read_then_took_stands_once_and_is_said_read(designing):
    designing.write_all(TINY, VERDICTS)
    outcome = designing.go({"choice": "lookup", "about": LIKE_THE_CHILD}, VERDICTS)
    read = designing.go({"choice": "read", "file": EXAMPLE_GOAL, "where": "examples"}, VERDICTS)
    designing.go(LISTING, VERDICTS)
    summary = designing.summary()

    assert outcome["found"]["examples"][0][example_lookup.TEXTS][EXAMPLE_GOAL] == read["read"]["text"]
    for part in FOLDER_PARTS:
        _, view = _sent(summary, part)
        assert view.count(read["read"]["text"]) == 1, part
    _, view = _sent(summary, part_of("goal.py"))
    assert f"THE EXAMPLE'S {EXAMPLE_GOAL}, as you read it" in view and _said_of(_checklist_line(view, "goal")[0], EXAMPLE_GOAL) == "read"
    # The others it brought, none read, are still said to be brought.
    assert _said_of(_checklist_line(view, "credit")[0], EXAMPLE_CREDIT) == "brought by a lookup"


def test_the_part_open_is_the_one_an_answer_names_or_else_the_one_its_step_worked_on(worked):
    outcomes = worked.outcomes
    goes = {outcome.get("did"): number for number, outcome in enumerate(outcomes, start=1)}
    written = [number for number, outcome in enumerate(outcomes, start=1) if outcome["did"] == "write"]
    assert opened([]) == "goal"
    assert opened(outcomes[: written[-1]]) == part_of(outcomes[written[-1] - 1]["file"])
    # A read of the working folder and a search leave open the part that was; an example's file opens its part.
    assert opened(outcomes[: goes["search"]]) == opened(outcomes[: goes["search"] - 1])
    assert opened(outcomes[: written[-1] + 1]) == part_of(outcomes[written[-1] - 1]["file"])
    assert opened(outcomes[: written[-1] + 2]) == "credit"
    named = [*copy.deepcopy(outcomes), {**outcomes[-1], OPEN: "stop_rule"}]
    assert opened(named) == "stop_rule"
    assert opened([*named, {"did": "check"}]) == WHOLE


def test_nothing_of_the_words_is_lost_each_piece_goes_always_with_a_part_or_under_its_condition(worked):
    words = design_task._choosing()
    cut = task_parts.pieces(words)
    assert "\n".join(piece for piece, _ in cut) == words
    reachable = {task_parts.ALWAYS, task_parts.MEASURES, task_parts.COMMISSIONS, *FOLDER_PARTS}
    assert all(set(to) <= reachable for _, to in cut)

    summary = worked.summary()
    plain = summary
    # Every condition holding: the parent counts measures, and the folder holds a message to its children.
    full = {
        **plain,
        "given": {**plain["given"], "measures": [{"name": "error", "meaning": "held-out error"}]},
        "files": {**plain["files"], PARTS_FOR_CHILDREN[0]: {"loads": True, "text": "def msg_to_child(child, summary, request):\n    return {}\n"}},
    }
    assert task_parts.conditions(full) == {task_parts.MEASURES, task_parts.COMMISSIONS} and task_parts.conditions(plain) == set()
    sent = {part: task_parts.instructions(words, full, part) for part in FOLDER_PARTS}
    for piece, to in cut:
        text = piece.strip("\n")
        if not text:
            continue
        holding = [part for part, words_sent in sent.items() if text in words_sent]
        assert holding, piece[:80]
        if task_parts.ALWAYS in to:
            assert holding == list(FOLDER_PARTS) and all(text in task_parts.instructions(words, plain, part) for part in FOLDER_PARTS)
        if set(to) <= {task_parts.MEASURES, task_parts.COMMISSIONS}:
            assert not any(text in task_parts.instructions(words, plain, part) for part in FOLDER_PARTS), piece[:80]


def test_every_opener_of_a_section_opens_a_line_of_that_section_of_the_words():
    """An opener that opens no line routes nothing: its paragraph stays with the piece before it. In a recorded round
    the paragraph naming the library's ready stop rules was listed with a full stop where its line has a comma, so it
    went with the credit part on 44 goes and with the stop rule's part on none."""

    lines_of: dict[str, list[str]] = {task_parts.OPENING: []}
    heading = task_parts.OPENING
    for line in design_task._choosing().split("\n"):
        if line and line in task_parts.SECTIONS:
            heading = line
            lines_of[heading] = []
        else:
            lines_of[heading].append(line)
    assert set(lines_of) == set(task_parts.SECTIONS)
    unmatched = [
        (heading, opener)
        for heading, (_, openers) in task_parts.SECTIONS.items()
        for opener, _ in openers
        if not any(line.startswith(opener) for line in lines_of[heading])
    ]
    assert unmatched == []


def test_the_words_with_any_part_open_are_fewer_than_the_words_whole_whatever_holds(worked):
    words = design_task._choosing()
    summary = worked.summary()
    full = {**summary, "given": {**summary["given"], "measures": [{"name": "error", "meaning": "held-out error"}]}}
    for part in FOLDER_PARTS:
        for held in (summary, full):
            assert len(task_parts.instructions(words, held, part)) < len(words), part


def test_a_real_ask_sends_the_view_and_words_of_the_part_the_answer_before_named(worked):
    worked.go({"choice": "search", "pattern": "error", "where": "working_folder", OPEN: "stop_rule"}, VERDICTS)
    summary = worked.summary()
    worked.go({"choice": "read", "file": "notes/listing.txt", "where": "working_folder"}, VERDICTS)

    assert summary[OPEN_PART] == "stop_rule" and worked.outcomes[-2][OPEN] == "stop_rule"
    words, view = _sent(summary, "stop_rule")
    assert worked.shown() == view and words in worked.words()
    assert "] stop_rule (the yield estimator and the stop rule): OPEN" in _checklist_line(view, "stop_rule")[0]
    # The part the form offers under "open" are the parts the checklist names.
    assert design_task.ANSWER_FORM["properties"][OPEN]["enum"] == list(FOLDER_PARTS)


def test_an_open_that_names_no_part_has_its_step_carried_out_and_opens_what_an_answer_naming_none_would(worked):
    before = worked.summary()[OPEN_PART]
    outcome = worked.go({"choice": "search", "pattern": "prints", "where": "working_folder", OPEN: "everything"}, VERDICTS)
    summary = worked.summary()
    read = worked.go({"choice": "read", "file": "credit.py", OPEN: "everything"}, VERDICTS)
    after_read = worked.summary()
    worked.go(LISTING, VERDICTS)

    assert outcome["did"] == "search" and outcome["found"]["count"] >= 1
    # A step that worked on no part leaves open the part open before; one that worked on a part opens that part.
    assert summary[OPEN_PART] == before and summary[NOT_A_PART] == "everything"
    assert read["read"]["found"] and before != part_of("credit.py")
    assert after_read[OPEN_PART] == part_of("credit.py") and after_read[NOT_A_PART] == "everything"
    said = [line for line in worked.shown().splitlines() if '"everything"' in line]
    assert len(said) == 1 and all(part in said[0] for part in FOLDER_PARTS)
    # Said once: the go after a usable "open" says nothing of it.
    assert worked.summary()[NOT_A_PART] is None


def test_a_file_left_out_after_a_refusal_stands_as_the_line_that_says_so(worked):
    summary = worked.summary()
    go = summary["brought_by"]["files"]["credit.py"]
    _, view = _sent({**summary, LEFT_OUT_GOES: [go]}, "credit")

    assert design_task.not_shown(go) in _open_block(view)
    assert task_parts.numbered(TINY["credit.py"]) not in view



# The parts every file of TINY belongs to.
TINY_PARTS = {part_of(file) for file in TINY}


def _marker(view: str, part: str) -> str:
    return _checklist_line(view, part)[0].split("[", 1)[1].split("]", 1)[0]


def _section(block: str, heading: str) -> str:
    return block.split(heading, 1)[1].split("\n\n", 1)[0] if heading in block else ""


def _listed_against(view: str, files: list[str]) -> int:
    """How many things the part open lists against it: each sentence a test said of one of its files, each question
    answered against it, each file of it that does not load; each check not passed and a real run that failed."""

    block = _open_block(view)
    tests = _section(block, "WHAT THE TESTS SAY OF IT")
    return (
        sum(1 for line in tests.splitlines() if any(line.startswith(f"  {file}, ") for file in files))
        + _section(block, "WHAT THE GRADERS FOUND OF IT").count("\n  AGAINST (")
        + block.count("(does not load)")
        + _section(block, "THE CHECKS").count(": NOT PASSED.")
        + len(re.findall(r"The real run at go \d+ failed\.", block))
    )


def test_a_parts_marker_changes_when_its_file_is_written_and_counts_what_the_part_open_lists_against_it(designing):
    designing.go(LISTING, VERDICTS)
    _, before = _sent(designing.summary(), "goal")
    designing.write_all(TINY, VERDICTS)
    summary = designing.summary()
    addressing = []
    for part in FOLDER_PARTS:
        _, view = _sent(summary, part)
        mark = _marker(view, part)
        if part in TINY_PARTS:
            # Written now: no longer to write, whatever else it says.
            assert _marker(before, part) == task_parts.TO_WRITE and mark != task_parts.TO_WRITE, part
        files = [file for file in summary["files"] if part_of(file) == part]
        if mark.endswith(task_parts.TO_ADDRESS):
            addressing.append(part)
            assert int(mark.split()[0]) == _listed_against(view, files), (part, mark)
        else:
            assert _listed_against(view, files) == 0, (part, mark)
    assert addressing
    # The line for the folder's files counts those written and names the parts with something to address.
    _, view = _sent(summary, "goal")
    [files_line] = [line for line in view.splitlines() if line.startswith("THE FILES: ")]
    needed = [file for file in PARTS if file not in PARTS_FOR_CHILDREN]
    assert files_line.startswith(f"THE FILES: {sum(file in TINY for file in needed)} of the {len(needed)} ")
    assert files_line.rstrip(".").split("something to address: ", 1)[1].split(", ") == addressing


def test_every_marker_code_can_give_is_said_in_the_words_every_go_is_sent(worked):
    words = design_task._choosing()
    summary = worked.summary()
    marks = (
        task_parts.TO_WRITE,
        task_parts.TO_ADDRESS,
        task_parts.NOT_ALL_SHOWN,
        task_parts.NOT_ALL_TESTED,
        task_parts.DONE,
        task_parts.ONLY_WITH_CHILDREN,
        task_parts.NOT_CHECKED,
    )
    for part in FOLDER_PARTS:
        sent = task_parts.instructions(words, summary, part)
        assert all(f"{mark}]" in sent for mark in marks), part
