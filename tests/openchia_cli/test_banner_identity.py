"""The banner names the version and exact commit of the running code, and whom plain words go to."""

from __future__ import annotations

from openchia_cli import openchia_banner
from openchia_cli.version_info import VersionInfo


def test_identity_text_names_version_branch_and_commit(monkeypatch) -> None:
    info = VersionInfo("0.0.0", "0.0.0+12.g80bacaaa", 12, "80bacaaa6880f39b7b297f39835", "main", "git", dirty=True)
    monkeypatch.setattr("openchia_cli.version_info.get_version_info", lambda: info)
    assert openchia_banner.code_identity_text() == "0.0.0+12 · main@80bacaaa68+dirty"


def test_tagless_checkout_shows_branch_and_commit_once(monkeypatch) -> None:
    info = VersionInfo("unknown", "git.a335059.dirty", None, "a335059aee0123456789", "main", "git", dirty=True)
    monkeypatch.setattr("openchia_cli.version_info.get_version_info", lambda: info)
    assert openchia_banner.code_identity_text() == "main@a335059aee+dirty"


def test_identity_text_degrades_to_unknown(monkeypatch) -> None:
    def boom():
        raise RuntimeError("no provenance")

    monkeypatch.setattr("openchia_cli.version_info.get_version_info", boom)
    assert openchia_banner.code_identity_text() == "version unknown"


def test_welcome_line_carries_the_identity_and_where_words_go(monkeypatch, tmp_path) -> None:
    monkeypatch.setattr(openchia_banner, "code_identity_text", lambda: "0.0.0+12 · main@80bacaaa68")
    nothing_open = openchia_banner.welcome_text()
    folder_open = openchia_banner.welcome_text(folder=tmp_path)
    assert nothing_open.startswith("OpenChia ready (0.0.0+12 · main@80bacaaa68).")
    assert "task of a new GPAL run" in nothing_open
    assert str(tmp_path) in folder_open and "designing Episode" in folder_open
