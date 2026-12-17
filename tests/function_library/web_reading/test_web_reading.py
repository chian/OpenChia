"""search_web and read_page: one search and one page read through the repository's web tools, in one step each.

The search service and the page reader behind the web tool are stood in for, so
nothing leaves the machine; everything between them and the Episode (the web
tool's own checks, its shortening of a long page, these functions' refusals) is
the real code.
"""

import asyncio
import uuid

import pytest

import agent.web_search_registry
import tools.web_tools
from function_library.web_reading.web_reading import read_page, search_web

# A public address of the internet, given as a number so that no name has to be looked up.
PUBLIC_PAGE = "http://93.184.215.14/paper"


class Service:
    """A search service that answers with ``answer`` and keeps every query it was sent."""

    name = "stand-in-search"

    def __init__(self, answer):
        self.answer = answer
        self.queries = []

    def supports_search(self):
        return True

    def search(self, query, limit):
        self.queries.append(query)
        return self.answer


@pytest.fixture
def service(monkeypatch):
    def install(answer):
        stood_in = Service(answer)
        monkeypatch.setattr(tools.web_tools, "_get_search_backend", lambda: "")
        monkeypatch.setattr(tools.web_tools, "_rescue_eligible", lambda provider: False)
        monkeypatch.setattr(agent.web_search_registry, "get_active_search_provider", lambda: stood_in)
        return stood_in

    return install


@pytest.fixture
def pages(monkeypatch, tmp_path):
    """The page reader behind the web tool: answers each address from ``served`` and keeps every address asked."""
    asked = []
    served = {}
    monkeypatch.setenv("HERMES_HOME", str(tmp_path))

    async def fetch(provider, urls, format):
        asked.extend(urls)
        return [{"url": url, "title": "A paper", "content": served[url]} for url in urls]

    monkeypatch.setattr(tools.web_tools, "_resolve_extract_provider", lambda backend: (object(), None))
    monkeypatch.setattr(tools.web_tools, "_extract_safe_urls", fetch)
    return served, asked


def unique(words):
    # The web tool keeps answers for a while by query; a query of its own keeps one test from seeing another's.
    return f"{words} {uuid.uuid4().hex}"


def test_a_search_answers_with_what_the_service_found_in_its_order_and_no_more_than_asked(service):
    listed = [
        {"title": f"Result {n}", "url": f"https://example.org/{n}", "description": f"about {n}"} for n in range(8)
    ]
    given = listed[:1] + [{"title": "no address"}] + listed[1:]
    stood_in = service({"success": True, "data": {"web": given}})
    query = unique("transformer attention")

    answered = asyncio.run(search_web(query, 3))

    assert stood_in.queries == [query]
    assert answered["query"] == query and answered["error"] is None
    # Of the first three the service gave, those with an address, in its order; one with none is no result.
    assert answered["found"] == [item for item in given[:3] if "url" in item]


def test_a_failed_search_finds_nothing_and_says_why(service):
    service({"success": False, "error": "the monthly quota is spent"})

    answered = asyncio.run(search_web(unique("protein folding")))

    assert answered["found"] == []
    assert "quota is spent" in answered["error"]


@pytest.mark.parametrize("query", [
    "sk-ant-api03-abcdefghijklmnopqrstuvwxyz0123456789",
    "repo ghp_abcdefghijklmnopqrstuvwxyz0123456789AB",
    "ghp%5Fabcdefghijklmnopqrstuvwxyz0123456789AB",
    "",
    "   ",
])
def test_a_query_holding_a_secret_or_nothing_is_refused_before_it_is_sent(service, query):
    stood_in = service({"success": True, "data": {"web": []}})

    with pytest.raises(ValueError):
        asyncio.run(search_web(query))

    assert stood_in.queries == []


@pytest.mark.parametrize("results", [0, -2, True, 2.5])
def test_a_search_asked_for_no_whole_number_of_results_is_refused(service, results):
    stood_in = service({"success": True, "data": {"web": []}})

    with pytest.raises(ValueError):
        asyncio.run(search_web(unique("graphs"), results))

    assert stood_in.queries == []


def test_a_page_shorter_than_asked_comes_back_whole(pages):
    served, asked = pages
    page = "# A paper\n\nIt finds that the method works.\n"
    served[PUBLIC_PAGE] = page

    answered = asyncio.run(read_page(PUBLIC_PAGE, 5000))

    assert asked == [PUBLIC_PAGE]
    assert answered["text"] == page and answered["error"] is None and not answered["cut"]
    assert (answered["first_character"], answered["end_character"], answered["characters_in_page"]) == (0, len(page), len(page))


def test_a_long_page_is_read_in_parts_that_together_are_the_whole_page(pages):
    served, _asked = pages
    page = "\n".join(f"line {n} of the paper, which goes on" for n in range(2000))
    served[PUBLIC_PAGE] = page

    parts, start = [], 0
    while True:
        answered = asyncio.run(read_page(PUBLIC_PAGE, 3000, start))
        assert answered["error"] is None and answered["first_character"] == start
        assert answered["characters_in_page"] == len(page)
        parts.append(answered["text"])
        if not answered["cut"]:
            break
        start = answered["end_character"]

    assert len(parts) > 1 and "".join(parts) == page


def test_a_page_longer_than_the_web_tool_gives_at_once_is_still_read_whole_in_parts(pages):
    served, _asked = pages
    page = "".join(f"line {n} of a very long paper\n" for n in range(40000))
    assert len(page) > 500_000
    served[PUBLIC_PAGE] = page

    first = asyncio.run(read_page(PUBLIC_PAGE, 10, 0))
    last = asyncio.run(read_page(PUBLIC_PAGE, 10, len(page) - 10))

    assert first["whole_at"] and first["characters_in_page"] == len(page) and first["cut"]
    assert last["text"] == page[-10:] and not last["cut"]


@pytest.mark.parametrize("url", [
    "http://127.0.0.1/admin",
    "http://localhost:8080/",
    "http://10.1.2.3/notes",
    "http://169.254.169.254/latest/meta-data/",
    "http://[::1]/",
    "http://[::ffff:127.0.0.1]/",
])
def test_a_page_not_on_the_public_internet_is_not_read_and_the_answer_says_so(pages, url):
    _served, asked = pages

    answered = asyncio.run(read_page(url))

    assert asked == []
    assert answered["text"] == "" and not answered["cut"]
    assert "not a public address" in answered["error"]


@pytest.mark.parametrize("first", [-1, True, 1.5])
def test_a_start_that_is_no_whole_number_from_zero_is_refused(pages, first):
    _served, asked = pages

    with pytest.raises(ValueError):
        asyncio.run(read_page(PUBLIC_PAGE, 100, first))

    assert asked == []


@pytest.mark.parametrize("url", [
    "ftp://93.184.215.14/paper",
    "93.184.215.14/paper",
    "http://reader:hunter2@93.184.215.14/paper",
    "http://93.184.215.14/paper?token=abc123",
    "http://93.184.215.14/sk-ant-api03-abcdefghijklmnopqrstuvwxyz0123456789",
    "http://93.184.215.14:99999/paper",
    "",
])
def test_an_address_that_is_not_plain_or_carries_a_secret_is_refused_before_it_is_read(pages, url):
    _served, asked = pages

    with pytest.raises(ValueError):
        asyncio.run(read_page(url))

    assert asked == []
