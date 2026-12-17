"""Windows NT/device-namespace paths are rejected on the RAW string, before any resolution.

On Windows, merely resolving ``\\??\\UNC\\host\\share`` (or the ``\\\\?\\UNC\\`` /
``GLOBALROOT`` re-entry forms) initiates SMB authentication and leaks the user's
NTLM hash, and the prefixes bypass the Win32 normalization that prefix denylists
rely on. So the guard must fire on the model-supplied string before
``resolve()``/``realpath()``/the task-base join, on every platform.
"""

import unittest

from agent.file_safety import (
    get_read_block_error,
    get_write_denied_error,
    is_nt_namespace_path,
)

BLOCKED_PATHS = [
    "\\??\\UNC\\attacker.example\\share\\x",        # NT object namespace — the canonical leak form
    "\\??\\C:\\Windows\\System32\\config\\SAM",
    "/??/UNC/attacker.example/share/x",             # forward-slash spelling
    "\\\\.\\PhysicalDrive0",                        # Win32 device namespace
    "\\\\.\\pipe\\evil",
    "//./pipe/evil",
    "\\\\?\\UNC\\attacker.example\\share\\x",        # extended-length UNC (remote host)
    "\\\\?\\unc\\attacker.example\\share\\x",        # case-insensitive
    "\\\\?\\GLOBALROOT\\Device\\HarddiskVolume1\\x",  # NT-namespace re-entry
    "//?/UNC/attacker.example/share/x",
]

ALLOWED_PATHS = [
    "/tmp/test.py",
    "C:\\Users\\me\\notes.txt",
    "~/projects/readme.md",
    "relative/path.txt",
    "\\\\?\\C:\\Users\\me\\notes.txt",   # extended-length LOCAL drive: routine, no remote-auth trigger
    "\\\\server\\share\\file.txt",       # plain UNC share: separate policy question, not this guard
    "//server/share/file.txt",
    "/tmp/??/weird-dir/file",            # '??' mid-path is data, not a namespace marker
]


class TestNtNamespaceGuard(unittest.TestCase):
    def test_predicate_and_both_chokepoint_classifiers(self):
        for p in BLOCKED_PATHS:
            self.assertTrue(is_nt_namespace_path(p), p)
            self.assertIn("NT/device namespace", get_read_block_error(p) or "", p)
            self.assertIn("Write denied", get_write_denied_error(p) or "", p)
        for p in ALLOWED_PATHS:
            self.assertFalse(is_nt_namespace_path(p), p)
            self.assertNotIn("NT/device namespace", get_read_block_error(p) or "", p)
            self.assertNotIn("NT/device namespace", get_write_denied_error(p) or "", p)


if __name__ == "__main__":
    unittest.main()
