"""The panes as plain text: the tree of runs or folders, and the sections of the one selected."""

from __future__ import annotations

import json

from .model import Detail, Snapshot, display_text
from .navigation import Navigation


def position_text(snapshot: Snapshot) -> str:
    pos = snapshot.position
    where = pos.get("run_dir") or snapshot.identity
    state = "ended" if pos.get("ended") else "not ended"
    return display_text(f"{snapshot.title} · {where} · {pos.get('events', 0)} events · {state} · read {pos.get('observed_at', '')}")


def tree_text(snapshot: Snapshot, *, focus: str | None = None) -> str:
    navigation = Navigation()
    navigation.follow = False
    navigation.update(snapshot)
    navigation.expanded = {node.identity for node in snapshot.nodes}
    navigation.focus = focus
    lines = [position_text(snapshot)]
    for node, depth in navigation.visible():
        goes = f" · {node.counters['goes']} goes" if "goes" in node.counters else ""
        lines.append(f'{"  " * depth}{node.label} [{node.status}]{goes}: {node.summary}')
    lines.extend(f"GAP: {gap}" for gap in snapshot.gaps)
    return display_text("\n".join(lines))


def section_text(value) -> str:
    if isinstance(value, list) and all(isinstance(line, str) for line in value):
        return "\n".join(value)
    if isinstance(value, str):
        return value
    return json.dumps(value, ensure_ascii=False, indent=2)


def detail_text(detail: Detail, section: str | None = None) -> str:
    if section is not None:
        if section not in detail.sections:
            raise ValueError(f"Unknown section {section}; choose: {', '.join(detail.sections)}")
        return display_text(section_text(detail.sections[section]))
    return display_text("\n\n".join(f"{name}\n{section_text(value)}" for name, value in detail.sections.items()))
