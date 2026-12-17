import tempfile
import unittest
from pathlib import Path

import delduplicator


class EmptyDirTests(unittest.TestCase):
    def test_removes_nested_empty_and_keeps_root_files_and_quarantine(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            nested = root / "a" / "b"
            nested.mkdir(parents=True)
            keep = root / "c"
            keep.mkdir()
            (keep / "file.txt").write_text("x", encoding="utf-8")
            quarantine = root / "quarantine"
            (quarantine / "nested").mkdir(parents=True)
            ignored = root / "node_modules" / "pkg"
            ignored.mkdir(parents=True)

            removed = delduplicator._purge_empty_directories(root, quarantine, True)

            self.assertFalse(nested.exists())
            self.assertFalse((root / "a").exists())
            self.assertTrue(root.exists())
            self.assertTrue((keep / "file.txt").exists())
            self.assertTrue((quarantine / "nested").exists())
            self.assertTrue(ignored.exists())
            self.assertEqual(removed, 2)

    def test_simulation_does_not_remove(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            empty = root / "vacia"
            empty.mkdir()

            removed = delduplicator._purge_empty_directories(root, None, False)

            self.assertTrue(empty.exists())
            self.assertEqual(removed, 1)


if __name__ == "__main__":
    unittest.main()
