"""Basic import tests for the MALDETECT-X project foundation."""

from __future__ import annotations

import importlib
import unittest


class TestPackageImport(unittest.TestCase):
    """Verify that the maldetectx package can be imported successfully."""

    def test_package_imports(self) -> None:
        """The top-level package should import without error."""
        module = importlib.import_module("maldetectx")
        self.assertTrue(hasattr(module, "__version__"))

    def test_version_is_string(self) -> None:
        """The package should expose a string __version__ attribute."""
        import maldetectx

        self.assertIsInstance(maldetectx.__version__, str)
        self.assertGreater(len(maldetectx.__version__), 0)

    def test_main_module_imports(self) -> None:
        """The __main__ entry point module should import without error."""
        module = importlib.import_module("maldetectx.__main__")
        self.assertTrue(hasattr(module, "main"))


if __name__ == "__main__":
    unittest.main()