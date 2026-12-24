import hashlib
from pathlib import Path
import shutil
import tempfile
import unittest
import zipfile

from build import build, inline


@unittest.skipUnless(shutil.which("pandoc"), "Pandoc required")
class BuildTests(unittest.TestCase):
    def test_repeatable_editions(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "source"
            source.mkdir()
            (source / "01.md").write_text("# Raíces\n\nUna **prueba** local.\n", encoding="utf-8")
            for name in ("first", "second"):
                build(source, root / name, "Prueba", "es", 1767225600)
            for filename in ("book.pdf", "print-6x9.pdf", "book.epub", "build.json"):
                self.assertEqual(hashlib.sha256((root / "first" / filename).read_bytes()).digest(),
                                 hashlib.sha256((root / "second" / filename).read_bytes()).digest())
            with zipfile.ZipFile(root / "first" / "book.epub") as book:
                self.assertEqual(book.read("mimetype"), b"application/epub+zip")
            self.assertIn(b"/MediaBox [ 0 0 432 648 ]", (root / "first" / "print-6x9.pdf").read_bytes())

    def test_quoted_inline(self):
        quoted = {"t": "Quoted", "c": [{"t": "DoubleQuote"}, [{"t": "Str", "c": "governor"}]]}
        self.assertEqual(inline([quoted]), "“governor”")
        quoted["c"][0]["t"] = "SingleQuote"
        self.assertEqual(inline([quoted]), "‘governor’")

    def test_unsupported_content_fails_without_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "source"
            source.mkdir()
            (source / "01.md").write_text("![image](missing.png)\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                build(source, root / "output", "Test", "en", 1767225600)
            self.assertFalse((root / "output").exists())


if __name__ == "__main__":
    unittest.main()
