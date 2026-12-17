"""The tree of versions of an Episode folder, kept beside it.

Every change an Episode makes to a folder it improves is saved as a version, so a change that made the folder worse
can be left by naming an earlier version. These tests hold the store to that: a version holds the folder exactly, the
same contents are the same version, the tree outlives the process that made it, evidence stays with its version, and
a run a record holds is tied to the version whose files ran, by the hash the run itself recorded.
"""

from __future__ import annotations

import asyncio
import json
import shutil
import subprocess
import sys
from pathlib import Path

from episode_runtime.folder_runner import RECORD, run_tree
from gpal.episodic_workflow.episode_support import version_tree
from gpal.episodic_workflow.episode_support.version_tree import (
    attach_evidence,
    check_out_version,
    files_of,
    identity,
    read_tree,
    run_identity,
    save_version,
    store_of,
    tie_real_runs,
)
from episode_runtime.episode_folder import SETTINGS_FILE, content_hash, problems

REPO = Path(__file__).resolve().parents[3]
EXAMPLE_CHILD = REPO / "tests" / "episode_runtime" / "episode_folder_example" / "parent" / "child"


def _folder(tmp_path: Path) -> Path:
    folder = tmp_path / "children" / "square_root"
    shutil.copytree(EXAMPLE_CHILD, folder, ignore=shutil.ignore_patterns("__pycache__"))
    return folder


def _save(folder: Path, made_from, said: str) -> dict:
    return asyncio.run(save_version(str(folder), made_from, said, "a test"))


def test_a_changed_folder_is_a_second_version_and_checking_out_the_first_gives_the_folder_back_byte_for_byte(tmp_path):
    folder = _folder(tmp_path)
    before = files_of(folder)
    first = _save(folder, None, "as written")
    (folder / "task.py").write_text("async def go(summary, tools, children):\n    return {}\n", encoding="utf-8")
    (folder / "notes").mkdir()
    (folder / "notes" / "added.py").write_text("ADDED = 1\n", encoding="utf-8")
    (folder / "helpers.py").write_text("HELPED = 1\n", encoding="utf-8")
    second = _save(folder, first["version"], "task rewritten, files added")

    nodes = {node["number"]: node for node in read_tree(folder)}
    assert first["new"] and second["new"] and first["version"] != second["version"]
    assert nodes[second["version"]]["from"] == first["version"]
    assert set(nodes[second["version"]]["changed"]["files"]) == {"task.py", "notes/added.py", "helpers.py"}

    out = asyncio.run(check_out_version(str(folder), first["version"]))

    assert out["error"] is None
    assert files_of(folder) == before
    assert not (folder / "notes").exists()
    assert identity(files_of(folder)) == nodes[first["version"]]["id"]
    # The tree is kept beside the folder, never inside it.
    assert store_of(folder).parent.parent == folder.parent and not store_of(folder).is_relative_to(folder)


def test_the_same_contents_are_the_same_version_whichever_version_they_were_reached_from(tmp_path):
    folder = _folder(tmp_path)
    task = (folder / "task.py").read_text(encoding="utf-8")
    first = _save(folder, None, "as written")
    (folder / "task.py").write_text(task + "\n# one\n", encoding="utf-8")
    one = _save(folder, first["version"], "one line added")
    (folder / "task.py").write_text(task + "\n# two\n", encoding="utf-8")
    two = _save(folder, one["version"], "the line changed")
    # Back to what the first held, reached from the third; and to what the second held, reached from the first.
    (folder / "task.py").write_text(task, encoding="utf-8")
    again = _save(folder, two["version"], "the line taken out")
    asyncio.run(check_out_version(str(folder), first["version"]))
    (folder / "task.py").write_text(task + "\n# one\n", encoding="utf-8")
    one_again = _save(folder, first["version"], "one line added again")

    assert again["version"] == first["version"] and not again["new"]
    assert one_again["version"] == one["version"] and not one_again["new"]
    nodes = {node["number"]: node for node in read_tree(folder)}
    assert len(nodes) == 3
    assert two["version"] in [reach["from"] for reach in nodes[first["version"]]["reached"]]
    assert [node["number"] for node in version_tree.made_from(list(nodes.values()), two["version"])] == [first["version"]]


def test_the_tree_and_its_evidence_are_there_again_for_a_new_run_that_opens_the_same_store(tmp_path):
    folder = _folder(tmp_path)
    first = _save(folder, None, "as written")
    (folder / "goal.py").write_text((folder / "goal.py").read_text(encoding="utf-8") + "\n# revised\n", encoding="utf-8")
    second = _save(folder, first["version"], "goal revised")
    evidence = {"kind": "judged", "score_seen": 4.5}
    asyncio.run(attach_evidence(str(folder), second["version"], evidence))

    # Another process, which holds nothing of this one, opens the store.
    script = (
        "import json, sys\n"
        "from gpal.episodic_workflow.episode_support.version_tree import read_tree\n"
        "print(json.dumps(read_tree(sys.argv[1])))\n"
    )
    done = subprocess.run([sys.executable, "-B", "-c", script, str(folder)], capture_output=True, text=True, cwd=REPO, timeout=300)

    assert done.returncode == 0, done.stderr[-2000:]
    assert json.loads(done.stdout) == read_tree(folder)
    seen = {node["number"]: node for node in json.loads(done.stdout)}
    assert seen[second["version"]]["from"] == first["version"]
    assert seen[second["version"]]["evidence"] == [evidence]


def test_evidence_attached_to_a_version_comes_back_with_it_and_with_no_other(tmp_path):
    folder = _folder(tmp_path)
    first = _save(folder, None, "as written")
    (folder / "credit.py").write_text((folder / "credit.py").read_text(encoding="utf-8") + "\n# changed\n", encoding="utf-8")
    second = _save(folder, first["version"], "credit changed")
    learned = {"kind": "judged", "tests": {"levels": {"static": 0.5}}}

    attached = asyncio.run(attach_evidence(str(folder), second["version"], learned))
    again = asyncio.run(attach_evidence(str(folder), second["version"], learned))

    nodes = {node["number"]: node for node in read_tree(folder)}
    assert attached["attached"] and not again["attached"]
    assert nodes[second["version"]]["evidence"] == [learned]
    assert nodes[first["version"]]["evidence"] == []


def test_a_version_is_named_by_the_hash_a_run_records_of_its_folder(tmp_path):
    folder = _folder(tmp_path)
    alone = files_of(folder)
    # A child Episode folder inside is an Episode of its own: content_hash leaves it out, the version holds it.
    shutil.copytree(EXAMPLE_CHILD, folder / "inner", ignore=shutil.ignore_patterns("__pycache__"))
    with_child = files_of(folder)

    assert identity(alone) == run_identity(alone)
    assert run_identity(with_child) == content_hash(folder)
    assert identity(with_child) != identity(alone) and run_identity(with_child) == run_identity(alone)


def test_a_real_run_in_a_record_is_tied_to_the_version_whose_contents_ran(tmp_path):
    folder = _folder(tmp_path)
    first = _save(folder, None, "as written")
    (folder / "goal.py").write_text((folder / "goal.py").read_text(encoding="utf-8") + "\n# revised\n", encoding="utf-8")
    second = _save(folder, first["version"], "goal revised")
    asyncio.run(check_out_version(str(folder), first["version"]))
    message = {"settle": "the square root of 4", "for": "shown here", "asked": ["root"], "given": {"number": 4}}
    record_dir = tmp_path / "record"

    asyncio.run(run_tree(folder, message, record_dir=record_dir, supplies={}))
    tied = asyncio.run(tie_real_runs(str(folder), str(record_dir / RECORD)))

    assert tied["error"] is None
    assert [each["versions"] for each in tied["tied"]] == [[first["version"]]]
    nodes = {node["number"]: node for node in read_tree(folder)}
    real = [entry for entry in nodes[first["version"]]["evidence"] if entry["kind"] == "real"]
    assert len(real) == 1 and real[0]["run"] == tied["tied"][0]["run"] and real[0]["goes"] >= 1
    assert nodes[second["version"]]["evidence"] == []
    # Read again, the same run stands in its own place and is not counted twice.
    asyncio.run(tie_real_runs(str(folder), str(record_dir / RECORD)))
    assert len([entry for entry in read_tree(folder)[first["version"] - 1]["evidence"] if entry["kind"] == "real"]) == 1


def test_a_settings_change_is_a_version_of_the_same_tree_as_the_file_changes_and_a_run_under_it_is_tied_to_it(tmp_path):
    folder = _folder(tmp_path)
    first = _save(folder, None, "as written")
    (folder / "task.py").write_text((folder / "task.py").read_text(encoding="utf-8") + "\n# revised\n", encoding="utf-8")
    revised = _save(folder, first["version"], "patch task.py")
    (folder / SETTINGS_FILE).write_text(json.dumps({"enough": 0.5}), encoding="utf-8")
    assert problems(folder) == []
    tuned = _save(folder, revised["version"], "settings: enough 0.0001 -> 0.5")

    nodes = {node["number"]: node for node in read_tree(folder)}
    assert tuned["new"] and nodes[tuned["version"]]["from"] == revised["version"]
    assert set(nodes[tuned["version"]]["changed"]["files"]) == {SETTINGS_FILE}
    assert sorted(nodes) == [first["version"], revised["version"], tuned["version"]]

    message = {"settle": "the square root of 4", "for": "shown here", "asked": ["root"], "given": {"number": 4}}
    asyncio.run(run_tree(folder, message, record_dir=tmp_path / "record", supplies={}))
    tied = asyncio.run(tie_real_runs(str(folder), str(tmp_path / "record" / RECORD)))

    assert [each["versions"] for each in tied["tied"]] == [[tuned["version"]]]
