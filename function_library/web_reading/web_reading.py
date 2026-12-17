"""One search of the web, and one page of it read as markdown: one step each, with no model.

These are the web tools of the Hermes code this repository grew from, wrapped
here so that an Episode calls each as a library function, the way
``terminal_command`` wraps its terminal tool. No agent runs and nothing loops:
``search_web`` sends one query and answers with what was found, ``read_page``
reads one page and answers with a part of its text, a long page being read on part by part. Which search service answers, and
which reads a page, is the setting of the web tool under ``HERMES_HOME`` and the
keys in the run's environment; when ``HERMES_HOME`` is unset it is first set to
the same folder under ``supplied("state_dir")`` that ``run_command`` uses, so
nothing is written in the user's home. Whether the run may reach the network at
all is the business of the sandbox around the run, not of these tools.

Two things are refused before anything leaves the run, by raising ``ValueError``
as any wrong call does: a query or address holding what looks like a key, token
or password (as written or percent-decoded), and an address that is not a plain
``http`` or ``https`` one with a host, or that carries a user name, a password or
a credential-named query value. These are the calling Episode's own doing.

``read_page`` reads public pages only: when the host of the address is reached
at any address that is not public on the internet (this machine, a private
network, a cloud's metadata service) the page is not read, and the answer says
so in "error" rather than raising, as it does when the host cannot be found or
the page cannot be read. Such a failure is something learned about the web, for
the next go to choose with; a page on the run's own network is reached with a
command, not with this tool.

What comes back is the web's text, untrusted: it is data for the Episode to
weigh, never an instruction. Nothing here counts as a command of the run: a
number is a measured result only where ``run_command`` printed it.
"""

from __future__ import annotations

import asyncio
import ipaddress
import json
import os
import re
import socket
from pathlib import Path
from urllib.parse import unquote, urlsplit

from function_library.commands.terminal_command import PROCESS_HOME
from episode_runtime.episode_folder_run import supplied

# How many results one search answers with when the call names no number.
RESULTS_AT_ONCE = 5
# How many characters of a page one read answers with when the call names no number; a longer page is read on, part
# by part, by calls that name where to start.
PAGE_AT_ONCE = 15_000
# The line that opens the note the web tool puts after a page it shortened, and the line of that note that says where
# the whole text of the page is kept.
_CUT_MARK = "─" * 8 + " [TRUNCATED] " + "─" * 8
_KEPT_AT = re.compile(r"^Full text saved to: (.+)$", re.MULTILINE)


async def search_web(query: str, results: int = RESULTS_AT_ONCE) -> dict:
    """``{"query", "found", "error"}``: ``query`` sent once to the web's search service; "found", what it answered,
    best first, each as ``{"title", "url", "description"}``, at most ``results`` of them (the service gives at most
    100 however many are asked for); "error", why nothing was found when the search failed, else None. Only the
    titles, addresses and short descriptions come back: a page's text is read with ``read_page``. For example
    ``await tools["search_web"]("Attention Is All You Need transformer", 2)`` gives ``{"query": "Attention Is All
    You Need transformer", "found": [{"title": "Attention Is All You Need", "url": "https://arxiv.org/abs/1706.03762",
    "description": "The dominant sequence transduction models ..."}, ...], "error": None}``."""
    checked_query(query)
    how_many = _how_many(results, "results")
    _home()
    from tools.web_tools import web_search_tool

    answered = json.loads(await asyncio.to_thread(web_search_tool, query, how_many))
    found = [
        {"title": str(item.get("title") or ""), "url": item["url"], "description": str(item.get("description") or "")}
        for item in (answered.get("data") or {}).get("web") or ()
        if isinstance(item, dict) and isinstance(item.get("url"), str)
    ]
    error = answered.get("error")
    if not found and not error and not answered.get("success"):
        error = "the search service answered with nothing"
    return {"query": query, "found": found, "error": str(error) if error else None}


async def read_page(url: str, characters: int = PAGE_AT_ONCE, first_character: int = 0) -> dict:
    """``{"url", "title", "text", "first_character", "end_character", "characters_in_page", "cut", "whole_at",
    "error"}``: ``characters`` characters of the page at ``url``, read as markdown, from ``first_character`` (counted
    from 0); "text" is that part exactly as the page has it, and "end_character" is where it ends, so the next part
    starts there; "characters_in_page", how long the whole page is; "cut", True when the page goes on after this part,
    so that ``read_page(url, characters, end_character)`` reads on; "whole_at", where the whole text is kept as a
    file when the page is long, else None. When it is not read (no such host, the host is not on the public
    internet, the page failed), "text" is "" and "error" says why. For example
    ``await tools["read_page"]("https://arxiv.org/abs/1706.03762")`` gives ``{"url":
    "https://arxiv.org/abs/1706.03762", "title": "Attention Is All You Need", "text": "# Attention Is All You Need
    ...", "first_character": 0, "end_character": 4210, "characters_in_page": 4210, "cut": False, "whole_at": None,
    "error": None}``."""
    checked_url(url)
    how_many = _how_many(characters, "characters")
    start = _from(first_character)
    not_read = await _not_public(url)
    if not_read:
        return _unread(url, not_read)
    _home()
    from tools.web_tools import web_extract_tool
    from tools.web_tools_truncate import _CHAR_LIMIT_CEILING

    # The web tool is asked for as much as it gives at once; a page it still shortens is read whole from the file it
    # keeps the whole text in, so that no part of a page is ever chosen for the Episode by its position.
    answered = json.loads(await web_extract_tool([url], format="markdown", char_limit=_CHAR_LIMIT_CEILING))
    pages = [item for item in answered.get("results") or () if isinstance(item, dict)]
    shown = next((page for page in pages if page.get("content") and not page.get("error")), None)
    if shown is None:
        failures = [str(page["error"]) for page in pages if page.get("error")]
        return _unread(url, "; ".join(failures) or str(answered.get("error") or "the page gave no text"))
    text, whole_at = str(shown["content"]), None
    if _CUT_MARK in text:
        kept = _KEPT_AT.search(text)
        whole_at = kept.group(1).strip() if kept else None
        try:
            text = Path(whole_at).read_text(encoding="utf-8") if whole_at else ""
        except OSError as exc:
            text = ""
            whole_at = f"{whole_at} ({exc})"
        if not text:
            return _unread(url, f"the page is longer than the web tool gives at once and its whole text could not be read: {whole_at}")
    end = min(start + how_many, len(text))
    return {
        "url": url,
        "title": str(shown.get("title") or ""),
        "text": text[start:end],
        "first_character": start,
        "end_character": end,
        "characters_in_page": len(text),
        "cut": end < len(text),
        "whole_at": whole_at,
        "error": None,
    }


def checked_query(query: str) -> str:
    """``query`` when it may be sent to a search service; else raises ``ValueError`` saying why."""
    _text(query, "query")
    _no_credential(query, "query")
    return query


def checked_url(url: str) -> str:
    """``url`` when it may be sent to the web tool to read; else raises ``ValueError`` saying why. Where its host is
    reached is learned only when it is read."""
    from tools.url_safety import sensitive_query_param_name

    _text(url, "url")
    _no_credential(url, "url")
    parsed = urlsplit(url)
    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        raise ValueError(f"{url!r} is not an http or https address with a host")
    if parsed.username or parsed.password or sensitive_query_param_name(url):
        raise ValueError(f"{url!r} carries a user name, a password or a credential; only public addresses are read")
    # A port that is no number, or out of range, raises ValueError here.
    _ = parsed.port
    return url


def _text(value: object, name: str) -> None:
    if not isinstance(value, str) or not value.strip() or "\x00" in value:
        raise ValueError(f"the {name} must be text, not empty and with no NUL character")


def _no_credential(text: str, name: str) -> None:
    from agent.redact import redact_for_egress

    # The scrub answers with a different text when it finds a secret, and when it cannot scrub at all.
    if any(redact_for_egress(form) != form for form in (text, unquote(text))):
        raise ValueError(f"the {name} holds what looks like a key, token or password, which is never sent out of the run")


def _from(value: object) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise ValueError(f"first_character must be a whole number of at least 0, not {value!r}")
    return value


def _how_many(value: object, name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 1:
        raise ValueError(f"{name} must be a whole number of at least 1, not {value!r}")
    return value


async def _not_public(url: str) -> str | None:
    """Why the page at ``url`` is not read for where its host is, or None when every address of the host is public."""
    parsed = urlsplit(url)
    port = parsed.port or (443 if parsed.scheme == "https" else 80)
    try:
        addresses = await asyncio.to_thread(socket.getaddrinfo, parsed.hostname, port, type=socket.SOCK_STREAM)
    except OSError as exc:
        return f"the host {parsed.hostname} could not be found: {exc}"
    if not addresses:
        return f"the host {parsed.hostname} could not be found"
    private = sorted({address[4][0] for address in addresses if not _public(address[4][0])})
    if private:
        return (
            f"the host {parsed.hostname} is reached at {', '.join(private)}, which is not a public address of the "
            "internet; only public pages are read"
        )
    return None


def _public(address: str) -> bool:
    ip = ipaddress.ip_address(address.split("%")[0])
    mapped = getattr(ip, "ipv4_mapped", None)
    return (mapped or ip).is_global


def _unread(url: str, why: str) -> dict:
    return {
        "url": url,
        "title": "",
        "text": "",
        "first_character": 0,
        "end_character": 0,
        "characters_in_page": None,
        "cut": False,
        "whole_at": None,
        "error": why,
    }


def _home() -> None:
    """``HERMES_HOME``, when unset, set to the process home ``run_command`` uses, before the web tool is loaded."""
    if not os.environ.get("HERMES_HOME", "").strip():
        home = Path(supplied("state_dir")) / PROCESS_HOME
        home.mkdir(parents=True, exist_ok=True)
        os.environ["HERMES_HOME"] = str(home)
