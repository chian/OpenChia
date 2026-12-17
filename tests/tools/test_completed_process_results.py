"""Completed work remains retrievable when its finite CLI owner exits."""

from collections import Counter
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]


def _new_background_notifications(messages, seen_counts):
    """Count new history occurrences, not positions shifted by request assembly."""
    counts = Counter(
        m["content"] for m in messages
        if m["role"] == "user"
        and isinstance(m.get("content"), str)
        and m["content"].startswith("[IMPORTANT: Background process ")
    )
    new = []
    for content, count in counts.items():
        new.extend([content] * max(0, count - seen_counts[content]))
        seen_counts[content] = max(seen_counts[content], count)
    return new


def test_background_notification_history_replay_is_not_new_delivery():
    notice = "[IMPORTANT: Background process proc_a exited (exit code 7).]"
    seen_counts = Counter()
    first = [{"role": "system", "content": "first"}, {"role": "user", "content": notice}]
    shifted = [{"role": "system", "content": "second"}, {"role": "user", "content": "query"}, *first[1:]]
    assert _new_background_notifications(first, seen_counts) == [notice]
    assert _new_background_notifications(shifted, seen_counts) == []
    assert _new_background_notifications([*shifted, first[1]], seen_counts) == [notice]
