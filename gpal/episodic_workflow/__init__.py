"""GPAL's Episodes, each found by its folder.

``root`` is the fixed root Episode that stays for a whole benchmark task; the
designing Episode ``design_child`` is a folder inside it, and each Episode the
root has built is a folder written during the run. ``episode_support`` is
GPAL's support for reusable tools that more than one Episode binds by name;
whatever only one Episode uses stays in that Episode's own folder.
"""
