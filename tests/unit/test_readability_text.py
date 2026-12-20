# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Unit tests for scripts/readability_text.py: the scoring behind the gate.

Every expected number below is worked by hand in the comment beside it, so
a change to a counter shows up as a changed count, not a drifted score.

Run with `make test` (python3 -m unittest discover -s tests/unit).
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

import readability_text as rt

NBSP = "\u00a0"
NNBSP = "\u202f"


class EnglishSyllables(unittest.TestCase):
    def test_dictionary_counts(self) -> None:
        cases = {
            "cat": 1, "the": 1, "use": 1, "makes": 1, "loved": 1, "used": 1,
            "people": 2, "simple": 2, "table": 2, "little": 2, "places": 2,
            "wanted": 2, "nation": 2, "social": 2, "lovely": 2, "mammal": 2,
            "hybrid": 2, "creature": 2, "platypus": 3, "seemingly": 3,
            "media": 3, "australian": 4, "reptilian": 4, "while": 1,
            "boxes": 2, "pages": 2, "themes": 1,
        }
        for word, count in cases.items():
            with self.subTest(word=word):
                self.assertEqual(rt.syllables_en(word), count)

    def test_apostrophes_and_case(self) -> None:
        self.assertEqual(rt.syllables_en("Don't"), 1)
        self.assertEqual(rt.syllables_en("TEAM"), 1)

    def test_numbers_are_one_syllable(self) -> None:
        self.assertEqual(rt.syllables_en("2026"), 1)
        self.assertEqual(rt.syllables_en("3.5"), 1)


class FrenchSyllables(unittest.TestCase):
    def test_spoken_counts(self) -> None:
        # Spoken syllables: a final mute e (and its plural -es) is silent,
        # é before a vowel and a diaeresis open a new syllable, the u of
        # qu/gu is not a vowel.
        cases = {
            "maison": 2, "réalité": 4, "théâtre": 2, "naïf": 2, "été": 2,
            "table": 1, "tables": 1, "les": 1, "le": 1, "vie": 1, "elle": 1,
            "facile": 2, "musique": 2, "nous": 1, "aimons": 2, "quelque": 1,
            "beau": 1, "oiseau": 2, "aujourd'hui": 3, "l'équipe": 2,
            "conçu": 2, "créé": 2,
        }
        for word, count in cases.items():
            with self.subTest(word=word):
                self.assertEqual(rt.syllables_fr(word), count)


class Tokens(unittest.TestCase):
    def test_words_keep_contractions_and_numbers(self) -> None:
        self.assertEqual(rt.words("Don't stop: 3.5 times, 1,200 users."),
                         ["Don't", "stop", "3.5", "times", "1,200", "users"])

    def test_french_spacing_and_elision(self) -> None:
        text = f"Prix{NBSP}: 3,5{NNBSP}€{NNBSP}! L’équipe d'abord."
        self.assertEqual(rt.words(text), ["Prix", "3,5", "L’équipe", "d'abord"])


class Sentences(unittest.TestCase):
    def split(self, text: str, lang: str = "en") -> list[str]:
        return rt.sentences(text, lang)

    def test_plain(self) -> None:
        self.assertEqual(self.split("The cat sat. The dog ran! Did it? Yes."),
                         ["The cat sat.", "The dog ran!", "Did it?", "Yes."])

    def test_abbreviations_do_not_split(self) -> None:
        self.assertEqual(len(self.split("Use e.g. a short list. Then stop.")), 2)
        self.assertEqual(len(self.split("Dr. Smith arrived at 9 a.m. today. He left.")), 2)
        self.assertEqual(len(self.split("Compare A vs. B, i.e. two. Done.")), 2)

    def test_decimals_and_versions_do_not_split(self) -> None:
        self.assertEqual(len(self.split("It costs 3.5 dollars in v1.2. Fine.")), 2)

    def test_ellipsis_and_quotes(self) -> None:
        self.assertEqual(len(self.split("Wait… Then go.")), 2)
        self.assertEqual(len(self.split('He said "Go." Then he left.')), 2)

    def test_text_without_final_stop_is_one_sentence(self) -> None:
        self.assertEqual(self.split("Fast builds"), ["Fast builds"])
        self.assertEqual(self.split("   "), [])

    def test_french_spaced_punctuation(self) -> None:
        text = f"Bonjour{NNBSP}! Comment allez-vous{NBSP}? Très bien. «{NBSP}Oui{NBSP}» dit-il."
        self.assertEqual(len(self.split(text, "fr")), 4)

    def test_french_abbreviations(self) -> None:
        self.assertEqual(len(self.split("M. Dupont arrive. Il part.", "fr")), 2)
        self.assertEqual(len(self.split("Voir p. ex. la page 3. Merci.", "fr")), 2)
        self.assertEqual(len(self.split("Mme. Roy, cf. note, etc. puis rien. Fin.", "fr")), 2)


class Formulas(unittest.TestCase):
    def test_flesch_wikipedia_example(self) -> None:
        # "The Australian platypus is seemingly a hybrid of a mammal and
        # reptilian creature.": 13 words, 1 sentence, 26 syllables.
        # 206.835 - 1.015 * 13 - 84.6 * 2 = 24.44
        self.assertAlmostEqual(rt.flesch(13, 1, 26), 24.44, places=2)
        sentence = ("The Australian platypus is seemingly a hybrid of a mammal "
                    "and reptilian creature.")
        self.assertEqual(sum(rt.syllables_en(w) for w in rt.words(sentence)), 26)

    def test_kandel_moles(self) -> None:
        # 207 - 1.015 * 4.5 - 73.6 * (12 / 9) = 104.299...
        self.assertAlmostEqual(rt.kandel_moles(9, 2, 12), 104.2992, places=3)

    def test_empty_counts_score_nothing(self) -> None:
        self.assertIsNone(rt.flesch(0, 0, 0))
        self.assertIsNone(rt.kandel_moles(0, 1, 0))


class ScoreText(unittest.TestCase):
    def test_english_sample(self) -> None:
        # Our1 team1 builds1 simple2 tools1 / People2 use1 them1 each1 day1:
        # 10 words, 2 sentences, 12 syllables.
        # 206.835 - 1.015 * 5 - 84.6 * 1.2 = 100.24
        stats = rt.score(["Our team builds simple tools. People use them each day."], "en")
        self.assertEqual((stats.words, stats.sentences, stats.syllables), (10, 2, 12))
        self.assertAlmostEqual(stats.ease, 100.24, places=2)
        self.assertEqual(stats.max_sentence, 5)

    def test_french_sample(self) -> None:
        # Nous1 aimons2 la1 musique2 / Elle1 rend1 la1 vie1 facile2:
        # 9 words, 2 sentences, 12 syllables -> Kandel-Moles 104.299
        stats = rt.score(["Nous aimons la musique. Elle rend la vie facile."], "fr")
        self.assertEqual((stats.words, stats.sentences, stats.syllables), (9, 2, 12))
        self.assertAlmostEqual(stats.ease, 104.2992, places=3)

    def test_proper_nouns_leave_the_syllable_measure(self) -> None:
        # "Jo met Northwind Logistics today.": Northwind and Logistics are
        # capitalised mid-sentence, so only Jo1 met1 today2 are measured
        # for syllables; sentence length still counts all 5 words.
        stats = rt.score(["Jo met Northwind Logistics today."], "en")
        self.assertEqual((stats.words, stats.syllables, stats.measured_words), (5, 4, 3))
        # 206.835 - 1.015 * 5 - 84.6 * 4 / 3 = 89.0
        self.assertAlmostEqual(stats.ease, 89.0, places=1)

    def test_long_sentences_are_listed(self) -> None:
        long = " ".join(["word"] * 26) + "."
        stats = rt.score([long + " Short one."], "en")
        self.assertEqual(stats.max_sentence, 26)
        self.assertEqual(len(stats.long_sentences), 1)


class Passive(unittest.TestCase):
    def test_english(self) -> None:
        self.assertTrue(rt.is_passive("The file was created by the team.", "en"))
        self.assertTrue(rt.is_passive("The page is written in plain words.", "en"))
        self.assertTrue(rt.is_passive("Results are quickly sent.", "en"))
        self.assertFalse(rt.is_passive("The team created the file.", "en"))
        self.assertFalse(rt.is_passive("The red dog is here.", "en"))

    def test_french(self) -> None:
        self.assertTrue(rt.is_passive("Le site est conçu par l’équipe.", "fr"))
        self.assertTrue(rt.is_passive("Le fichier a été créé hier.", "fr"))
        self.assertTrue(rt.is_passive("Les pages sont écrites en français.", "fr"))
        self.assertFalse(rt.is_passive("Elle est venue hier.", "fr"))
        self.assertFalse(rt.is_passive("L’équipe écrit les pages.", "fr"))
        # Adverbs and pronouns that merely end like a participle.
        self.assertFalse(rt.is_passive("C’est aussi plus simple.", "fr"))
        self.assertFalse(rt.is_passive("Ils sont tous ici, et c’est gratuit.", "fr"))


class ThroatClearing(unittest.TestCase):
    def test_english(self) -> None:
        self.assertEqual(rt.throat_clearing("In today’s fast world, teams ship.", "en"), "in today's")
        self.assertEqual(rt.throat_clearing("Welcome to Acme", "en"), "welcome to")
        self.assertEqual(rt.throat_clearing("When it comes to tax, ask.", "en"), "when it comes to")
        self.assertIsNone(rt.throat_clearing("Acme files your tax.", "en"))

    def test_french(self) -> None:
        self.assertEqual(rt.throat_clearing("Bienvenue sur le site.", "fr"), "bienvenue")
        self.assertEqual(rt.throat_clearing("De nos jours, tout va vite.", "fr"), "de nos jours")
        self.assertEqual(rt.throat_clearing("À l’heure actuelle, rien.", "fr"), "à l'heure actuelle")
        self.assertIsNone(rt.throat_clearing("Acme dépose vos comptes.", "fr"))


if __name__ == "__main__":
    unittest.main()
