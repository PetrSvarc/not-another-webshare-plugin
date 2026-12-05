"""Regression test for the Kodi entry point with flat search enabled."""
import runpy
import sys
import unittest
from pathlib import Path
from types import ModuleType
from unittest.mock import Mock, patch


class FlatSearchEntrypointTest(unittest.TestCase):
    def test_routes_without_installing_grouped_search(self):
        path = Path(__file__).resolve().parents[1] / "main.py"
        legacy = ModuleType("yawsp")
        legacy.router = Mock()
        grouped = ModuleType("search_results_ui")
        grouped.install = Mock()
        with patch.dict(sys.modules, {"yawsp": legacy, "search_results_ui": grouped}), patch.object(
            sys, "argv", ["plugin://plugin.video.nawsp", "1", "?action=search"]
        ):
            runpy.run_path(str(path), run_name="__main__")
        legacy.router.assert_called_once_with("action=search")
        grouped.install.assert_not_called()
