"""patch V4A provider gate (#95681).

V4A is the OpenAI apply_patch dialect; the dual-mode schema taxed every
non-OpenAI session ~149 tok/call for a format their models weren't
trained on. Base schema = replace-only (mode gone, path/old/new required);
the V4A layer renders only for OpenAI-family mains. Handler accepts both
shapes from any model (replay compat; mode defaults to replace).
"""
import json
import os
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

import tools.file_tools as ft


class TestPatchV4AGate(unittest.TestCase):


    def test_handler_accepts_both_shapes_regardless(self):
        """Wire compat: replace works without mode; V4A applies even from
        sessions whose schema never advertised it."""
        work = tempfile.mkdtemp(prefix="v4a_t_")
        f1 = os.path.join(work, "a.txt")
        open(f1, "w").write("alpha beta\n")
        r = json.loads(ft.patch_tool(path=f1, old_string="beta", new_string="B"))
        self.assertFalse(r.get("error"), r)
        v4a = (
            "*** Begin Patch\n"
            f"*** Update File: {f1}\n@@\n-alpha B\n+A B\n"
            "*** End Patch"
        )
        r = json.loads(ft.patch_tool(mode="patch", patch=v4a))
        self.assertFalse(r.get("error"), r)
        self.assertEqual(open(f1).read().strip(), "A B")


if __name__ == "__main__":
    unittest.main()
