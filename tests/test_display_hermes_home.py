"""display_hermes_home() renders POSIX separators on every platform.

Maintainer catch (#95681 arc): on Windows with a custom HERMES_HOME under
the user profile (e.g. AppData/Local/hermes), ``"~/" +
str(home.relative_to(Path.home()))`` produced the mixed-separator chimera
``~/AppData\\Local\\hermes`` — which then leaked into every consumer that
appends sub-paths (the skill_manage schema showed the agent
``~/AppData\\Local\\hermes/skills/``). The ``~/`` shorthand implies POSIX
rendering; the whole string must be consistent.
"""
import os
import sys
import unittest
from pathlib import Path, PureWindowsPath
from unittest.mock import patch

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))


class TestDisplayHermesHomePosix(unittest.TestCase):
    def test_nested_home_renders_forward_slashes(self):
        """Simulate the Windows shape portably: home nested several levels
        under the user profile must render with forward slashes only."""
        import hermes_constants as hc

        fake_userhome = Path.home()
        nested = fake_userhome / "AppData" / "Local" / "hermes"
        with patch.object(hc, "get_hermes_home", return_value=nested):
            out = hc.display_hermes_home()
        self.assertEqual(out, "~/AppData/Local/hermes")
        self.assertNotIn("\\", out)

    def test_default_home_unchanged(self):
        import hermes_constants as hc

        with patch.object(hc, "get_hermes_home",
                          return_value=Path.home() / ".hermes"):
            out = hc.display_hermes_home()
        self.assertEqual(out, "~/.hermes")

    def test_outside_home_falls_back_to_absolute(self):
        import hermes_constants as hc

        outside = Path("/opt/hermes-custom") if os.name != "nt" else Path("C:/opt/hermes-custom")
        with patch.object(hc, "get_hermes_home", return_value=outside):
            out = hc.display_hermes_home()
        self.assertEqual(out, str(outside))


if __name__ == "__main__":
    unittest.main()
