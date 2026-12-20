#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Reading-ease scoring for English and French prose, standard library only.

English is scored with Flesch Reading Ease, French with Kandel-Moles, the
French adaptation of the same formula:

    Flesch        206.835 - 1.015 * words/sentences - 84.6 * syllables/words
    Kandel-Moles  207     - 1.015 * words/sentences - 73.6 * syllables/words

Both want spoken syllables. Counting them without a dictionary is a
heuristic, and its limits are part of the gate's contract:

- English counts vowel groups, drops a silent final e (but keeps the -le
  of "table"), drops -es and -ed where they are not voiced, then applies
  the add and subtract patterns of Lingua::EN::Syllable. Words such as
  "create" (one group, two syllables) or "business" (three groups, two
  syllables) miss by one; over a page the errors mostly cancel.
- French counts vowel groups, ignores the u of qu/gu before a vowel, opens a
  new syllable at a diaeresis and at é before a vowel, and treats a final
  mute e (and -es) as silent, as speech does. The -ent of a plural verb is
  counted, which over-counts "parlent" by one.
- A number is one word of one syllable: numerals are the plain-language
  choice and are not penalised for the words a reader would say aloud.
- Proper nouns (a capitalised word that is not the first of its sentence)
  count towards sentence length but leave the syllable average, as the
  brief excludes them from the measure: a product name is not jargon.

Sentences split after . ! ? or an ellipsis, followed by space and an
upper-case letter, digit or opening quote, so decimals (3.5), versions
(v1.2), lower-case continuations (e.g. a, a.m. today) and the abbreviations
listed below do not split. French puts a (narrow) no-break space before
! ? : ; and inside guillemets; both are ordinary white space here.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field

LONG_SENTENCE = 25

NUMBER = r"\d+(?:[.,]\d+)*"
WORD_RE = re.compile(rf"{NUMBER}|[^\W_]+(?:['’\-][^\W_]+)*")
NUMBER_RE = re.compile(rf"^{NUMBER}$")

# --- English syllables -------------------------------------------------------

EN_VOWELS = re.compile(r"[aeiouy]+")
# Lingua::EN::Syllable's corrections, less the -le and -ed cases handled
# before counting.
EN_SUBTRACT = [re.compile(p) for p in (
    "cial", "tia", "cius", "cious", "giu", "ion", "iou", "sia$", ".ely$",
)]
EN_ADD = [re.compile(p) for p in (
    "ia", "riet", "dien", "iu", "io", "ii", "[aeiou]{3}", "^mc", "ism$",
    "[^l]lien", "^coa[dglx].", "[^gq]ua[^auieo]", "dnt$",
)]


def _en_stem(word: str) -> str:
    """Drop the endings English does not voice."""
    if re.search(r"[^aeiouy]le$", word):
        return word  # ta-ble, peo-ple: the -le is a syllable
    if re.search(r"(?:[sxz]|ch|sh|[cg])es$", word):
        return word  # box-es, pag-es, plac-es
    if re.search(r"[^td]ed$", word) or word.endswith("es"):
        return word[:-2]  # loved, makes
    if word.endswith("e"):
        return word[:-1]
    return word


def syllables_en(token: str) -> int:
    """Spoken syllables in one English word (numbers count as one)."""
    if NUMBER_RE.match(token):
        return 1
    word = re.sub(r"[^a-z]", "", token.lower())
    if not word:
        return 0
    stem = _en_stem(word)
    count = len(EN_VOWELS.findall(stem))
    count += sum(1 for p in EN_ADD if p.search(word))
    count -= sum(1 for p in EN_SUBTRACT if p.search(word))
    return max(1, count)


# --- French syllables --------------------------------------------------------

FR_VOWEL = "aeiouyàâäéèêëîïôöùûüÿœæ"
FR_GROUP = re.compile(f"[{FR_VOWEL}]+")
# Elided articles and pronouns: l'équipe is one word of the noun's length.
FR_ELISION = re.compile(r"^(?:l|d|j|m|n|s|t|c|qu|jusqu|lorsqu|puisqu)['’]")


def _fr_groups(word: str) -> int:
    """Vowel groups, split at a diaeresis and at é before another vowel."""
    word = re.sub(r"é(?=[aeiouyàâéèêîôû])", "é|", word)
    word = re.sub(r"(?<=[aeiouy])([ïüë])", r"|\1", word)
    return sum(len(FR_GROUP.findall(part)) for part in word.split("|"))


def syllables_fr(token: str) -> int:
    """Spoken syllables in one French word (numbers count as one)."""
    if NUMBER_RE.match(token):
        return 1
    word = FR_ELISION.sub("", token.lower())
    word = re.sub(rf"[^a-z{FR_VOWEL}ç]", "", word)
    # The u of qu and gu before a vowel is not sounded: mu-sique.
    word = re.sub(r"([qg])u(?=[aeiouyéèêàâîïôû])", r"\1", word)
    if not word:
        return 0
    if len(word) > 2 and word[-1] in "sx":
        word = word[:-1]
    if word.endswith("e") and _fr_groups(word[:-1]):
        word = word[:-1]  # mute e: ta-ble is one spoken syllable
    return max(1, _fr_groups(word))


SYLLABLES = {"en": syllables_en, "fr": syllables_fr}

# --- Sentences ---------------------------------------------------------------

ABBREVIATIONS = {
    "en": {"e.g", "i.e", "etc", "vs", "mr", "mrs", "ms", "dr", "prof", "st",
           "no", "inc", "ltd", "co", "corp", "approx", "fig", "jan", "feb",
           "mar", "apr", "jun", "jul", "aug", "sep", "sept", "oct", "nov",
           "dec", "u.s", "u.k", "a.m", "p.m", "vol", "ch", "p", "pp", "cf"},
    "fr": {"m", "mm", "mme", "mmes", "mlle", "dr", "pr", "etc", "cf", "p",
           "ex", "env", "av", "apr", "j.-c", "n°", "nº", "vol", "chap",
           "fig", "éd", "st", "ste", "ed"},
}
BOUNDARY = re.compile(r"(?:\.{3}|…|[.!?])+[\"'”’»)\]]*(?=\s+[\"'“‘«(\[]?\s*[A-ZÀ-ÖØ-Þ0-9«“\"])")
SPACES = re.compile(r"[\s\u00a0\u202f\u2009]+")


def _abbreviation_before(text: str, end: int, lang: str) -> bool:
    """True when the full stop ending at `end` closes an abbreviation."""
    if text[end - 1] != ".":
        return False
    match = re.search(r"(\S+)\.$", text[:end])
    if not match:
        return False
    token = match.group(1).lower().lstrip("(\"'«“")
    if len(token) == 1 and token.isalpha():
        return True  # an initial: J. Smith, M. Dupont
    return token in ABBREVIATIONS.get(lang, set()) or token in ABBREVIATIONS["en"]


def sentences(text: str, lang: str = "en") -> list[str]:
    """Split a block of prose into sentences."""
    text = SPACES.sub(" ", text).strip()
    if not text:
        return []
    out, start = [], 0
    for match in BOUNDARY.finditer(text):
        if _abbreviation_before(text, match.end(), lang) and text[match.end() - 1] == ".":
            continue
        out.append(text[start:match.end()].strip())
        start = match.end()
    tail = text[start:].strip()
    if tail:
        out.append(tail)
    return [s for s in out if words(s)]


def words(text: str) -> list[str]:
    """Word tokens: letters with inner apostrophes or hyphens, or a number."""
    return WORD_RE.findall(text)


# --- Formulas ----------------------------------------------------------------


def _ease(asl: float, asw: float, lang: str) -> float:
    if lang == "fr":
        return 207 - 1.015 * asl - 73.6 * asw
    return 206.835 - 1.015 * asl - 84.6 * asw


def flesch(n_words: int, n_sentences: int, n_syllables: int) -> float | None:
    if not n_words or not n_sentences:
        return None
    return _ease(n_words / n_sentences, n_syllables / n_words, "en")


def kandel_moles(n_words: int, n_sentences: int, n_syllables: int) -> float | None:
    if not n_words or not n_sentences:
        return None
    return _ease(n_words / n_sentences, n_syllables / n_words, "fr")


# --- Voice and openers -------------------------------------------------------

EN_IRREGULAR = ["arisen", "awoken", "borne", "beaten", "become", "begun", "bent", "bound", "bitten", "blown", "broken", "brought", "built", "burnt", "bought", "caught", "chosen", "come", "cut", "dealt", "done", "drawn", "driven", "eaten", "fallen", "fed", "felt", "fought", "found", "forbidden", "forgotten", "forgiven", "frozen", "given", "gone", "grown", "hung", "heard", "hidden", "hit", "held", "hurt", "kept", "known", "laid", "led", "left", "lent", "let", "lost", "made", "meant", "met", "paid", "put", "read", "ridden", "rung", "risen", "run", "said", "seen", "sought", "sold", "sent", "set", "shaken", "shown", "shut", "sung", "sunk", "sat", "slept", "spoken", "spent", "spun", "split", "spread", "stolen", "stuck", "struck", "sworn", "swept", "taken", "taught", "torn", "told", "thought", "thrown", "understood", "woken", "worn", "won", "written"]
EN_BE = r"(?:am|is|are|was|were|be|been|being|isn't|aren't|wasn't|weren't)"
EN_PASSIVE = re.compile(
    rf"\b{EN_BE}\s+(?:\w+ly\s+|not\s+)?(?:\w{{3,}}ed|{'|'.join(EN_IRREGULAR)})\b",
    re.IGNORECASE,
)
FR_ETRE = (r"(?:suis|es|est|sommes|êtes|sont|étais|était|étions|étiez|étaient|"
           r"fus|fut|furent|serai|sera|serons|serez|seront|serais|serait|"
           r"seraient|sois|soit|soyons|soyez|soient|être|été)")
# Verbs whose compound tenses take être: "elle est venue" is active.
FR_MOTION = (r"(?:(?:all|arriv|entr|rentr|mont|n|rest|tomb|retourn|pass|décéd)(?:é|ée|és|ées)"
             r"|(?:part|sort|repart|ressort)(?:i|ie|is|ies)"
             r"|(?:ven|deven|reven|parven|interven|descend)(?:u|ue|us|ues)|mort|morte|morts|mortes)\b")
# Common words that end like a participle and are not one.
FR_NOT_PARTICIPLE = (r"(?:aussi|ainsi|ici|parmi|lui|plus|tous|tout|toute|toutes|ceci|celui|"
                     r"oui|parfois|gratuite?s?|petite?s?|inclus|prête?s?|jusqu)\b")
FR_PASSIVE = re.compile(
    rf"\b{FR_ETRE}\s+(?:\w+ment\s+|pas\s+|déjà\s+|toujours\s+)?"
    rf"(?!{FR_MOTION})(?!{FR_NOT_PARTICIPLE})"
    r"\w{2,}(?:é|ée|és|ées|i|ie|is|ies|u|ue|us|ues|it|ite|its|ites|ert|erte|erts|ertes|int|inte|ints|intes)\b",
    re.IGNORECASE,
)


def is_passive(sentence: str, lang: str) -> bool:
    """Heuristic: a form of be/être followed by a past participle."""
    pattern = FR_PASSIVE if lang == "fr" else EN_PASSIVE
    return bool(pattern.search(sentence.replace("’", "'")))


OPENERS = {
    "en": (
        "in today's", "in this day and age", "when it comes to", "welcome to",
        "it is important to note", "it's important to note", "it goes without saying",
        "needless to say", "in the world of", "in an era", "in a world where",
        "as we all know", "at the end of the day", "first and foremost",
        "let's dive", "let us dive", "without further ado", "have you ever wondered",
        "look no further", "in the ever-", "in the fast-paced",
    ),
    "fr": (
        "à l'heure actuelle", "de nos jours", "aujourd'hui plus que jamais",
        "bienvenue", "dans le monde d'aujourd'hui", "dans un monde où",
        "il est important de noter", "il va sans dire", "en ce qui concerne",
        "quand il s'agit de", "lorsqu'il s'agit de", "force est de constater",
        "comme chacun sait", "sans plus attendre", "à l'ère du", "à l'ère de",
        "dans l'univers de", "nul n'est sans savoir", "il n'est pas sans savoir",
    ),
}


def throat_clearing(sentence: str, lang: str) -> str | None:
    """The filler opener a sentence starts with, if any."""
    start = SPACES.sub(" ", sentence.replace("’", "'")).strip().lstrip("\"'«“ ").lower()
    for opener in OPENERS.get(lang, OPENERS["en"]):
        if start.startswith(opener):
            return opener
    return None


# --- Scoring a page's prose --------------------------------------------------


@dataclass
class Stats:
    words: int = 0
    measured_words: int = 0
    sentences: int = 0
    syllables: int = 0
    max_sentence: int = 0
    passive: int = 0
    long_sentences: list[str] = field(default_factory=list)
    ease: float | None = None

    @property
    def avg_sentence(self) -> float:
        return self.words / self.sentences if self.sentences else 0.0


def _add_sentence(stats: Stats, sentence: str, lang: str) -> None:
    tokens = words(sentence)
    count = SYLLABLES.get(lang, syllables_en)
    stats.words += len(tokens)
    stats.sentences += 1
    stats.max_sentence = max(stats.max_sentence, len(tokens))
    if len(tokens) > LONG_SENTENCE:
        stats.long_sentences.append(sentence)
    if is_passive(sentence, lang):
        stats.passive += 1
    for i, token in enumerate(tokens):
        if i and token[:1].isupper():
            continue  # a proper noun: not measured for syllables
        stats.measured_words += 1
        stats.syllables += count(token)


def score(blocks: list[str], lang: str) -> Stats:
    """Reading ease and sentence statistics over blocks of prose."""
    stats = Stats()
    for block in blocks:
        for sentence in sentences(block, lang):
            _add_sentence(stats, sentence, lang)
    if stats.sentences and stats.measured_words:
        stats.ease = _ease(stats.avg_sentence, stats.syllables / stats.measured_words, lang)
    return stats
