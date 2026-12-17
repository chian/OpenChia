"""The banner the ``openchia`` interface opens with: a ChiaPet, the code it runs, and whom the human talks with."""

from __future__ import annotations

from rich.text import Text

NAME = "OpenChia"


def chia_art(width: int) -> Text:
    """A ChiaPet growing Episodes; a narrower one in a narrow terminal."""

    if width < 48:
        rows = (
            ("#80c875", r"   \|/"),
            ("#d99b76", "  (o o)  OpenChia"),
            ("#d99b76", r"  /___\  Episodes"),
        )
    else:
        rows = (
            ("#80c875", r"      \  |  /"),
            ("#a4d879", r"    \\ \ | / //"),
            ("#80c875", "     .vvvvvvv."),
            ("#a4d879", r"    /vvvvvvvvv\     OpenChia"),
            ("#d99b76", r"   /  o     o  \    builds Episodes on GPAL"),
            ("#e7af87", "  (      ^      )"),
            ("#d99b76", r"   \   \___/   /"),
            ("#d99b76", "    '._     _.'"),
        )
    art = Text(no_wrap=True, overflow="crop")
    for index, (style, line) in enumerate(rows):
        if index:
            art.append("\n")
        art.append(line, style=style)
    return art


def code_identity_text() -> str:
    """Version plus the exact commit the running code came from.

    ``<display version> · <branch>@<10-char sha>[+dirty]`` from the shared
    provenance resolver (install stamp, then live git); ``version unknown``
    when neither is available, never an exception at banner time.
    """
    try:
        from openchia_cli.version_info import get_version_info

        info = get_version_info()
    except Exception:  # the banner must open whatever the provenance resolver meets
        return "version unknown"
    # A tagless checkout's display version is "git.<sha>[.dirty]", which the commit part below says more precisely.
    parts = [] if info.base_version == "unknown" else [info.display_version]
    if info.commit:
        branch = f"{info.branch}@" if info.branch else ""
        parts.append(f"{branch}{info.commit[:10]}{'+dirty' if info.dirty else ''}")
    return " · ".join(parts) or info.display_version


def welcome_text(folder=None, run_dir=None) -> str:
    """The first line: the code's identity, and whom plain words go to now."""

    if run_dir is not None:
        to = f"plain words go to the Episode at work in {run_dir}"
    elif folder is not None:
        to = f"plain words go to the designing Episode working on {folder}"
    else:
        to = "plain words are the task of a new GPAL run; /open <folder> to work on an Episode"
    return f"{NAME} ready ({code_identity_text()}). {to}. /help lists the commands."
