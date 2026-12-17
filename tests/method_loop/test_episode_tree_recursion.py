"""Behavior contracts for explicitly recursive Episode topology."""

from __future__ import annotations

import pytest

from method_loop.episode import EpisodeTree, Grain


def _grain(name: str) -> Grain:
    return Grain(
        name=name,
        unit=f"one {name} unit",
        result=f"one {name} result",
        controller=lambda _path: None,
    )


def test_undeclared_recursive_cycles_remain_invalid():
    root = _grain("root")
    child = _grain("child")

    with pytest.raises(ValueError, match="may self-nest only when declared"):
        EpisodeTree(root=root, children={root: (root,)})

    recursive = EpisodeTree(
        root=root,
        children={root: (root,)},
        self_nesting=(root.name,),
    )
    assert recursive.allowed_children(root.name) == (root,)

    with pytest.raises(ValueError, match="require explicit recursive_edges"):
        EpisodeTree(
            root=root,
            children={root: (child,), child: (root,)},
        )
