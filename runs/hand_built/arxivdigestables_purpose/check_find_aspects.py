"""Check the find_aspects Episode of the hand-built ArxivDIGESTables tree, fault by fault, with small scripted cases:
no benchmark run, no real model, no real asta call, nothing written.

    PYTHONPATH=. .venv/bin/python -B runs/hand_built/arxivdigestables_purpose/check_find_aspects.py

The goes are the folder's own task, summary, credit and report, driven here as the runner drives them, with a scripted
model and scripted command output. The output of a search is in the form the benchmark's tool really prints: the
texts under "real output text" below are copied, character for character, from the record of one real run (RECORD).
That record cuts every line after about 460 characters, so only the head of each search's output stands in it, and
no search in it is of several papers; the one output it holds whole is the tool's error. What follows a head here
(the rest of a passage's entry, the passages themselves, how the list and the item close) is written by hand in the
same printing form, with made-up passages, and is named so.
"""

import asyncio
import copy
import json
import re
from pathlib import Path

from episode_runtime.episode_folder import load, problems, release
from episode_runtime.episode_folder_messages import message_problems, report_problems

HERE = Path(__file__).resolve().parent
FOLDER = HERE / "choose_columns" / "find_aspects"
RECORD = HERE.parents[1] / "bench/asta/official/arxivdigestables_validation-edited-inkling-2-small-high-8/trials/3eba4711-4464-44e1-8ba4-a9b7a7b2580a/gpal/log.txt"

# -- real output text, copied from RECORD ------------------------------------------------------------------------------

# What three real searches printed, each of one paper, up to where the record cuts its line.
REAL_HEADS = {
    "743641": r'''[ContentText(internal=None, type='text', text='{\n  "data": [\n    {\n      "score": 0.10570325202124081,\n      "paper": {\n        "corpusId": "743641",\n        "title": "Large-Scale Evolution of Image Classifiers",''',
    "7315023": r'''[ContentText(internal=None, type='text', text='{\n  "data": [\n    {\n      "score": 0.3276843530888929,\n      "paper": {\n        "corpusId": "7315023",\n        "title": "A genetic programming approach to designing convolutional ''',
    "26945723": r'''[ContentText(internal=None, type='text', text='{\n  "data": [\n    {\n      "score": 0.27137188552042846,\n      "paper": {\n        "corpusId": "26945723",\n        "title": "Simple And Efficient Architecture Search for Convolutio''',
}
# The benchmark's own note before an output too long for it, with the start of that output, as the record holds it.
REAL_NOTE_HEAD = (
    "The output of your call to snippet_search was too long to be displayed.\nHere is a truncated version:\n<START_TOOL_OUTPUT>\n"
    r'''[ContentText(internal=None, type='text', text='{\n  "data": [\n    {\n      "score": 0.200'''
)
# What a search given bare ids printed, whole, with exit code 0.
REAL_ERROR = '{"error": "No valid corpus ids found in the input.", "allowed_paper_ids": ["CorpusId:743641", "CorpusId:206770867", "CorpusId:7315023", "CorpusId:23873820", "CorpusId:26945723"]}'

# -- written by hand, in the same printing form ---------------------------------------------------------------------

ITEM_OPENS = "[ContentText(internal=None, type='text', text='"
LIST_OPENS = r'{\n  "data": [\n    '
ITEM_CLOSES = "')]"  # the record never shows how an item closes; nothing read here goes by it
NOTE = REAL_NOTE_HEAD[: REAL_NOTE_HEAD.index(ITEM_OPENS)]
PASSAGES = {
    "743641": "Made-up passage one: alpha beta gamma delta.",
    "7315023": "Made-up passage two: it's said \"epsilon zeta\" – eta theta.",
    "26945723": "Made-up passage three: iota kappa lambda mu. Nu xi omicron pi rho sigma.",
}
IDS = list(PASSAGES)
assert all(head.startswith(ITEM_OPENS + LIST_OPENS) for head in REAL_HEADS.values())


def as_printed(fragment):
    """A piece of JSON text as Python prints it inside the string of a ContentText, which it writes between single
    quotes because the JSON holds double quotes."""
    return repr(fragment + '"')[1:-2]


def entry(pid, passage, more=""):
    """The entry of one passage: the real head of that paper's search from where its entry opens, the title closed
    where the record cut it, then, by hand, the end of the entry with a made-up passage."""
    head = REAL_HEADS[pid][len(ITEM_OPENS + LIST_OPENS):]
    closing = "" if head.endswith('",') else ' (cut by the record)",'
    return head + as_printed(closing + '\n        "written_by_hand_from_here": true\n      },\n      "snippet": {\n        "text": ' + json.dumps(passage) + more + "\n      }\n    }")


def document(passages, more=None):
    """One JSON object of passages as the tool prints it: {"data": [an entry for each passage]}."""
    return LIST_OPENS + as_printed(",\n    ").join(entry(pid, passage, (more or {}).get(pid, "")) for pid, passage in passages.items()) + as_printed("\n  ]\n}")


def output_of(*documents):
    return ITEM_OPENS + "".join(documents) + ITEM_CLOSES


SEVERAL = output_of(document(PASSAGES))

PAPERS = [{"paper_id": pid, "title": f"Made-up title {number}", "abstract": f"Made-up abstract {number}."} for number, pid in enumerate(IDS, start=1)]
PURPOSE = "a made-up purpose: a table in a survey, for a reader choosing between the methods"
EXPLORE = "a made-up wish: what each paper says about its own method"


def message(**more):
    return {"settle": "the aspects on which these papers can be set side by side, found in their full text, each with each paper's own words on it",
            "for": "choosing the columns of a comparison table of these papers", "asked": ["aspects"],
            "given": {"task": "A made-up task statement: build a table that compares the given papers, one row a paper.", "caption": "A made-up caption",
                      "papers": PAPERS, "purpose": PURPOSE, "explore": EXPLORE, **more}}


# -- the folder, and goes made as the runner makes them --------------------------------------------------------------

LOADED = load(FOLDER)
TASK, SUMMARY, CREDIT, REPORT, READ, GOAL = (LOADED.parts[name] for name in ("task", "internal_summary", "credit", "final_to_parent", "read_from_parent", "goal"))
CHOOSES, READS_PART = "chooses the next step", "reads a part of its view"
FAILED = []


def check(what, holds, shown=""):
    print(("  ok    " if holds else "  FAIL  ") + what + (f": {shown}" if shown != "" else ""))
    if not holds:
        FAILED.append(what)


class Run:
    """One run of the folder's own files with a scripted model (``model(role, text)`` gives an answer, or an
    exception to raise) and scripted commands (``printed(command)`` gives the exit code and the output)."""

    def __init__(self, sent, model, printed):
        assert message_problems(LOADED, sent) == []
        self.given, self.outcomes, self.asks, self.clock = READ.read_from_parent(sent), [], [], 0.0
        self.model, self.printed = model, printed

    async def ask_model(self, role, instructions, text, admit, form):
        self.asks.append({"role": role, "text": text, "form": form})
        answer = self.model(role, text)
        if isinstance(answer, Exception):
            raise answer
        try:
            return admit(copy.deepcopy(answer))
        except TASK.Rejection as refused:
            refused.rejected = json.dumps(answer)  # as ask_model fills in what the model gave
            raise

    async def run_command(self, command):
        code, output = self.printed(command)
        return {"command": command, "exit_code": code, "output": output}

    async def now(self):
        self.clock += 1.0
        return self.clock

    def summary(self):
        return SUMMARY.internal_summary(self.given, self.outcomes)

    def credit(self):
        return CREDIT.credit(self.summary())

    async def go(self):
        """One go; gives what the model was shown to choose by, and the summary after the go."""
        asked = len(self.asks)
        self.outcomes.append(await TASK.go(self.summary(), {"ask_model": self.ask_model, "run_command": self.run_command, "now": self.now}, None))
        return self.asks[asked], self.summary()

    def report(self):
        report = REPORT.final_to_parent(self.summary(), ["aspects"])
        assert report_problems(LOADED, ["aspects"], report) == []
        return report


def scripted(*answers):
    """A model that gives these answers in turn, whoever asks."""
    left = iter(answers)
    return lambda role, text: next(left)


def search(*ids):
    return {"choice": "search", "searches": [{"query": "made-up words", "paper_ids": ",".join(ids)}]}


def found(aspect, pid, quote):
    return {"aspect": aspect, "paper_id": pid, "outcome": "found", "quote": quote, "has": "made-up words on it"}


def reading(*entries, came_out="found"):
    return {"came_out": came_out, "said": "made-up words on what it shows", "aspects": list(entries)}


def entries_of(summary):
    return {(aspect["aspect"], held["paper_id"], held["quote"]): held for aspect in summary["aspects"] for held in aspect["papers"]}


def passages_of(output, ids=IDS):
    """What the folder's own reading takes as each paper's, as words are compared."""
    return {pid: SUMMARY.norm(" ".join(strings)) for pid, strings in SUMMARY.printed_of(output, ids).items()}


def said(passage):
    return SUMMARY.norm(passage)


# -- the cases ------------------------------------------------------------------------------------------------------


def copies_are_real():
    print("The real text: copied from the record of a real run")
    if not RECORD.is_file():
        print(f"  (the record is not at {RECORD}; the copies cannot be set beside it here)")
        return
    record = RECORD.read_text(encoding="utf-8")
    copies = [*((f"the head of what the search of paper {pid} printed", head) for pid, head in REAL_HEADS.items()),
              ("the note before an output too long, with the start of that output", REAL_NOTE_HEAD), ("the tool's error, whole", REAL_ERROR)]
    for name, text in copies:
        check(f"{name} stands in the record as copied here", json.dumps(text)[1:-1] in record)


async def fault_1():
    print("Fault 1: real-form output of a search of several papers credits each paper its own passages")
    for written, ids in (("bare", IDS), ("as CorpusId:<n>", [f"CorpusId:{pid}" for pid in IDS])):
        of = passages_of(SEVERAL, ids)
        own = all(said(PASSAGES[pid]) in of.get(given, "") for pid, given in zip(IDS, ids))
        others = any(said(PASSAGES[pid]) in of.get(given, "") for pid in IDS for other, given in zip(IDS, ids) if other != pid)
        check(f"ids given {written}: each of the {len(ids)} papers is given its own passage, and no other paper's", own and not others, sorted(of))
    cut = SEVERAL[: SEVERAL.index("Nu xi")]
    for name, output in (("after the benchmark's note and cut off inside the last passage", NOTE + cut),
                         ("the same with an end mark after the cut, which the record does not show", NOTE + cut + "\n<END_TOOL_OUTPUT>\n")):
        of = passages_of(output)
        last = of.get(IDS[2], "")
        check(f"{name}: the whole passages stay their papers', the cut one is its paper's as far as it goes",
              all(said(PASSAGES[pid]) in of.get(pid, "") for pid in IDS[:2]) and last.endswith("iota kappa lambda mu.") and all("iota" not in of[pid] for pid in IDS[:2]), json.dumps(last[-45:]))
    of = passages_of(output_of(document({IDS[0]: PASSAGES[IDS[0]]}), document({IDS[1]: PASSAGES[IDS[1]]})))
    check("two JSON objects run together in one output: each is read, each paper its own", all(said(PASSAGES[pid]) in of.get(pid, "") for pid in IDS[:2]) and said(PASSAGES[IDS[1]]) not in of[IDS[0]])
    mention = output_of(document({pid: PASSAGES[pid] for pid in IDS[:2]}, {IDS[0]: ',\n        "made_up_mentions": [{"corpusId": "' + IDS[1] + '"}]'}))
    of = passages_of(mention)
    check("a passage that mentions another given paper's id stays its own paper's", said(PASSAGES[IDS[0]]) in of[IDS[0]] and said(PASSAGES[IDS[0]]) not in of[IDS[1]])

    as_it_is_printed = SEVERAL[SEVERAL.index("it\\'s said"):SEVERAL.index(" eta theta")]
    run = Run(message(), scripted(search(*IDS), reading(
        found("made-up aspect one", IDS[0], "alpha beta gamma"), found("made-up aspect one", f"CorpusId:{IDS[1]}", "it's said \"epsilon zeta\""),
        found("made-up aspect one", int(IDS[2]), "iota kappa lambda"), found("made-up aspect two", IDS[1], as_it_is_printed),
        found("made-up aspect two", IDS[0], "epsilon zeta"))), lambda command: (0, SEVERAL))
    _, summary = await run.go()
    held = entries_of(summary)
    check("one search of three papers, read: each paper's words, copied from its own passage, are found",
          all(held[("made-up aspect one", pid, quote)]["words_found"] for pid, quote in zip(IDS, ("alpha beta gamma", "it's said \"epsilon zeta\"", "iota kappa lambda"))))
    check("words copied as the output prints them, its escapes kept, are found too", held[("made-up aspect two", IDS[1], as_it_is_printed)]["words_found"], as_it_is_printed)
    check("words of another paper's passage are not found for this paper", not held[("made-up aspect two", IDS[0], "epsilon zeta")]["words_found"])
    check("the credit is that of one aspect held in three papers and one held in one", abs(run.credit() - (1 - 0.5 ** ((0.875 + 0.5) / 2))) < 1e-12, round(run.credit(), 4))


async def fault_2():
    print("Fault 2: a later search that prints the same words for another paper does not lower the credit")
    outputs = iter([output_of(document({IDS[0]: PASSAGES[IDS[0]]})), output_of(document({IDS[1]: PASSAGES[IDS[0]]}))])
    run = Run(message(), scripted(search(IDS[0]), reading(found("made-up aspect one", IDS[0], "alpha beta gamma")), search(IDS[1]), reading(came_out="nothing_there")),
              lambda command: (0, next(outputs)))
    await run.go()
    before = run.credit()
    _, summary = await run.go()
    first, second = (passages_of(command["output"]) for command in summary["commands"])
    check("the second search printed the same words of another paper", "alpha beta gamma" in first[IDS[0]] and "alpha beta gamma" in second[IDS[1]])
    check("the entry found after the first search is still found", entries_of(summary)[("made-up aspect one", IDS[0], "alpha beta gamma")]["words_found"])
    check("the credit after the second search is not below the credit after the first", run.credit() >= before > 0, f"{round(before, 4)}, then {round(run.credit(), 4)}")


async def fault_3():
    print("Fault 3: a view refused once is read whole again after the next choice")
    refusals = iter([TASK.RequestRefused("made-up refusal: the request is longer than the model reads")])
    answers = {TASK.READS: lambda: reading(), READS_PART: lambda: {"notes": "made-up notes on this part"}, CHOOSES: lambda: next(refusals, {"choice": "list"})}
    run = Run(message(), lambda role, text: answers[role](), lambda command: (0, json.dumps([{"name": "snippet_search", "made_up": True}])))
    limits = []
    while not any("choice" in outcome for outcome in run.outcomes):
        limits.append((await run.go())[1]["limit"])
    in_parts = [ask for ask in run.asks if ask["role"] == READS_PART]
    check("the view the service refused was then read in parts, in turn, to a choice", len(in_parts) >= 1 and limits[0] is not None, f"the size a part is brought under, after each go: {limits}")
    check("after the choice no size is held", limits[-1] is None)
    whole = TASK.shown(run.summary())
    shown, _ = await run.go()
    check("the next view is shown whole, at once", shown["role"] == CHOOSES and shown["text"] == whole, f"{len(shown['text'])} characters of {len(whole)}")


LONG = "\n".join(f"made-up line {number}: " + "word " * 18 for number in range(1, 9))


async def faults_4_and_5():
    print("Fault 4: a rejected part leaves every part not read named, shown at the next choice and reported under needs")
    unusable, answered = {"came_out": "found"}, []
    choices = iter([search(IDS[0]), {"choice": "read"}, {"choice": "list"}])

    def model(role, text):
        if role == CHOOSES:
            return next(choices)
        part = re.search(r"What it printed, characters (\d+) to (\d+) of the", text)
        if part is None or int(part.group(2)) - int(part.group(1)) > 120:
            return TASK.RequestRefused("made-up refusal: the request is longer than the model reads")
        answered.append(part.groups())
        return unusable if len(answered) == 2 else reading(came_out="nothing_there")
    run = Run(message(), model, lambda command: (0, LONG))
    _, summary = await run.go()
    command = summary["commands"][0]
    not_read = command["not_read"]
    read = [had["part"] for had in command["readings"]]
    tiles = sorted([*read, not_read["part"], *not_read["after"]])
    check("what it printed is, part by part, read, refused or named as not read, none left out",
          tiles[0][0] == 0 and tiles[-1][1] == len(LONG) and all(a[1] == b[0] for a, b in zip(tiles, tiles[1:])),
          f"read {read}, refused {not_read['part']}, not read {not_read['after']}")
    check("more than one part was still to be read when the answer was refused", len(not_read["after"]) > 1)
    needs = run.report()["needs"]
    for at, end in not_read["after"]:
        named = [need for need in needs if f"characters {at} to {end} of what" in need["what"]]
        check(f"characters {at} to {end} are under needs, as not_looked", len(named) == 1 and named[0]["why"].startswith("not_looked"))
    refused = [need for need in needs if need["why"].startswith("could_not_look: the answer could not be used")]
    check("the refused part is under needs, with what the answer gave and why", len(refused) == 1 and json.dumps(unusable) in refused[0]["why"] and '"said"' in refused[0]["why"], refused[0]["why"][:150])
    shown, summary = await run.go()
    check("the next choice is shown each part not read", all(f"characters {at} to {end} of what it printed" in shown["text"] for at, end in not_read["after"]))

    print("Fault 5: a reading made again keeps the reading refused before it")
    command = summary["commands"][0]
    check("that choice read it again, and the reading made again is in hand", command["not_read"] is None and len(command["readings"]) > len(read))
    check("the refused reading is still in the summary, with what it gave and why", command["readings_refused"] == [not_read], command["readings_refused"][0]["why"])
    needs = run.report()["needs"]
    kept = [need for need in needs if need["why"].startswith("could_not_look: the answer could not be used")]
    check("the report holds it under needs, saying it was read again", len(kept) == 1 and json.dumps(unusable) in kept[0]["why"] and kept[0]["why"].endswith("it was read again after that"))
    check("no part is reported as not read any more", not any(need["why"].startswith("not_looked: the reading stopped") for need in needs))
    shown, _ = await run.go()
    check("the next choice is shown it", "An earlier reading of it could not be had" in shown["text"] and json.dumps(unusable) in shown["text"])


async def fault_6():
    print("Fault 6: an aspect the parent already holds for a paper earns nothing when found again for that paper")
    known = [{"aspect": "Made-up aspect one", "papers": [{"paper_id": IDS[0], "quote": "alpha beta gamma", "has": "made-up words", "words_found": True}]}]
    both = (found("made-up aspect one", IDS[0], "alpha beta gamma"), found("made-up  ASPECT one", IDS[1], "epsilon zeta"))
    run = Run(message(known=known), scripted(search(*IDS), reading(*both)), lambda command: (0, SEVERAL))
    _, summary = await run.go()
    plain = Run(message(), scripted(search(*IDS), reading(*both)), lambda command: (0, SEVERAL))
    await plain.go()
    aspect = summary["aspects"][0]
    check("both papers' words are found", aspect["papers_with_words"] == sorted(IDS[:2]))
    check("the known paper is not counted, and the paper new to the known aspect is", aspect["papers_counted"] == [IDS[1]], aspect["papers_counted"])
    check("the credit is that of one paper on one aspect", abs(run.credit() - (1 - 0.5 ** 0.25)) < 1e-12, f"{round(run.credit(), 4)}, against {round(plain.credit(), 4)} with nothing known")
    check("the next choice is shown why it adds nothing", "your parent holds found words of this paper on this aspect already" in TASK.shown(summary))
    check("the reading is shown the name the parent holds the aspect under", "The aspects the parent holds already: Made-up aspect one" in run.asks[1]["text"])
    alone = Run(message(known=known), scripted(search(IDS[0]), reading(both[0])), lambda command: (0, output_of(document({IDS[0]: PASSAGES[IDS[0]]}))))
    _, summary = await alone.go()
    check("found again for its known paper alone, its words are found and it earns nothing", entries_of(summary)[("made-up aspect one", IDS[0], "alpha beta gamma")]["words_found"] and alone.credit() == 0.0, alone.credit())


async def fault_7():
    print("Fault 7: an entry that says the paper has nothing on the aspect earns nothing, and the form lets the model say so")
    nothing = {"aspect": "made-up aspect one", "paper_id": IDS[0], "outcome": "nothing_there", "quote": "alpha beta gamma"}
    run = Run(message(), scripted(search(*IDS), reading(nothing, {"aspect": "made-up aspect one", "paper_id": IDS[1], "outcome": "nothing_there"})), lambda command: (0, SEVERAL))
    _, summary = await run.go()
    check("its words are found in the paper's passage", entries_of(summary)[("made-up aspect one", IDS[0], "alpha beta gamma")]["words_found"])
    check("it counts for no paper, and the credit is 0", summary["aspects"][0]["papers_counted"] == [] and run.credit() == 0.0, run.credit())
    reported = run.report()["found"]["aspects"][0]["papers"]
    check("the report holds it as a finding of nothing_there for that paper, in the report's own fields",
          [paper["has"] for paper in reported] == ["nothing_there", "nothing_there"] and all(set(paper) == {"paper_id", "quote", "has", "words_found"} for paper in reported), reported[0])
    items = run.asks[1]["form"]["properties"]["aspects"]["items"]
    check("the form of a reading gives each entry the word to say it with", items["properties"]["outcome"]["enum"] == ["found", "nothing_there"], items["properties"]["outcome"]["enum"])
    entry_form, entry_right = TASK.form_and_check(TASK.ENTRY)
    refused = None
    try:
        entry_right({"aspect": "made-up aspect one", "paper_id": IDS[0], "outcome": "found"})
    except TASK.Rejection as rejection:
        refused = rejection.detail
    check("form and check of an entry are of one description: the form sent is the one it makes, and its check takes the entry above and refuses a found one that gives no words",
          items == entry_form and entry_right(dict(nothing))["outcome"] == "nothing_there" and refused is not None, refused)


async def fault_8():
    print("Fault 8: a tool error printed with exit code 0 is could_not_look, with all it printed kept, shown and reported")
    run = Run(message(), scripted(search(IDS[0]), reading(came_out="nothing_there"), {"choice": "list"}, reading()),
              lambda command: (0, REAL_ERROR if "snippet_search" in command else "[]"))
    _, summary = await run.go()
    command = summary["commands"][0]
    check("the reading said nothing_there, and code reads the tool's own error as could_not_look", command["readings"][0]["came_out"] == "nothing_there" and command["came_out"] == "could_not_look", command["tool_error"])
    check("all it printed is kept", command["output"] == REAL_ERROR)
    report = run.report()
    needs = [need for need in report["needs"] if need["what"] == command["command"]]
    check("it is reported under needs, with all it printed", len(needs) == 1 and needs[0]["why"].startswith("could_not_look") and REAL_ERROR in needs[0]["why"], needs[0]["why"][:95])
    check("the report does not pass it off as nothing_there", report["found"] == {} and report["not_settled"]["aspects"].startswith("could_not_look"), report["not_settled"]["aspects"][:60])
    shown, _ = await run.go()
    check("the next choice is shown all it printed, the ids the tool takes among it", shown["role"] == CHOOSES and REAL_ERROR in shown["text"])
    check("an object that says \"exception\" is read the same way, and passages are no error",
          SUMMARY.tool_error('{"exception": "made-up exception"}') == "made-up exception" and SUMMARY.tool_error(SEVERAL) is None and SUMMARY.tool_error(NOTE + SEVERAL[:400]) is None)


async def fault_9():
    print("Fault 9: what is looked for follows from what the table is for and what the parent wants explored")
    old = ("what it assumes", "what it builds", "sets itself apart")
    words = {"GOAL": GOAL.GOAL, "INSTRUCTIONS": TASK.INSTRUCTIONS, "READ_INSTRUCTIONS": TASK.READ_INSTRUCTIONS, "MEANING": CREDIT.MEANING}
    check("the words that fixed one kind of aspect stand in none of the goal, the instructions and the credit's meaning", not any(phrase in text for phrase in old for text in words.values()))
    check("goal and instructions say it follows from what the table is for and what the parent wants explored",
          all("is for" in words[name] and "explored" in words[name] and "reader of" in words[name] for name in ("GOAL", "INSTRUCTIONS", "READ_INSTRUCTIONS")))
    run = Run(message(), scripted(search(IDS[0]), reading()), lambda command: (0, output_of(document({IDS[0]: PASSAGES[IDS[0]]}))))
    await run.go()
    check("the choice and the reading are both shown the purpose and what the parent wants explored", all(PURPOSE in ask["text"] and EXPLORE in ask["text"] for ask in run.asks))
    print("  GOAL:", GOAL.GOAL)


async def main():
    print("problems:", problems(FOLDER))
    copies_are_real()
    for fault in (fault_1, fault_2, fault_3, faults_4_and_5, fault_6, fault_7, fault_8, fault_9):
        await fault()
    release(LOADED)
    print("every check holds" if not FAILED else f"{len(FAILED)} checks FAILED: " + "; ".join(FAILED))
    raise SystemExit(1 if FAILED else 0)


if __name__ == "__main__":
    asyncio.run(main())
