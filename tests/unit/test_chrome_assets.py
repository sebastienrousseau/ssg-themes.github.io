# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Regression tests for choosing shared chrome when optional assets tie."""
import importlib.util
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location('chrome_check', Path('scripts/chrome.py'))
chrome = importlib.util.module_from_spec(spec)
spec.loader.exec_module(chrome)


class ChromeAssetsTest(unittest.TestCase):
    def test_tie_prefers_shared_set_over_optional_page_stylesheet(self):
        base = frozenset({'base.css', 'theme.css'})
        code_page = base | {'highlight.css'}
        self.assertEqual(chrome.usual_assets([code_page, base, code_page, base]), base)

    def test_majority_still_detects_a_missing_shared_asset(self):
        base = frozenset({'base.css', 'theme.css'})
        missing_theme = frozenset({'base.css'})
        self.assertEqual(chrome.usual_assets([base, missing_theme, base]), base)

    def test_language_entry_links_may_differ_per_page(self):
        about = '<a class="ap-lang-item" href="/t/about/" data-lang="en">English (UK)</a>'
        home = '<a class="ap-lang-item" href="/t/" data-lang="en">English (UK)</a>'
        self.assertEqual(chrome.normalise(about), chrome.normalise(home))

    def test_other_links_still_count(self):
        self.assertNotEqual(chrome.normalise('<a href="/t/a/">A</a>'),
                            chrome.normalise('<a href="/t/b/">A</a>'))
