# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Checks the published Avela search data for both supported locales."""
import json
import unittest
from pathlib import Path


class AvelaSearchIndex(unittest.TestCase):
    def test_faq_answers_resolve_to_their_own_locale(self):
        root = Path('themes/avela/assets/_root')
        docs = json.loads((root / 'search.json').read_text())['docs']
        answers = json.loads((root / 'qa.json').read_text())['pairs']
        urls = {doc['u'] for doc in docs}
        self.assertLessEqual({'/faq/', '/fr/faq/', '/configuration/', '/fr/configuration/'}, urls)
        self.assertEqual(sum(pair['src'] == '/faq/' for pair in answers), 12)
        self.assertEqual(sum(pair['src'] == '/fr/faq/' for pair in answers), 12)
        self.assertTrue(all(pair['q'] and pair['a'] and pair['src'] in urls for pair in answers))
