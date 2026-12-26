"""Kontrola tłumaczeń dodatków bez instalacji Foundry, PF2e i Babele."""

import json
import re
import unittest
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
HTML = re.compile(r"</?[a-zA-Z][\w-]*\b[^>]*>")
GLYPH = re.compile(r'<span\b[^>]*class="[^"]*(?:action-glyph|pf2-icon)[^"]*"[^>]*>.*?</span>', re.S)
VARIABLE = re.compile(r"(?<!\])\{[\w][\w.:\-|]*\}")
KEY = re.compile(r"(?:COMP|PF2E|PFPT|TRIGGERTROVE|pf2e-ranged-combat)\.[\w.-]+")
ROLL = re.compile(r"(\[\[/(?:r|roll|gmr|gmroll|br|blindroll|sr|selfroll|pr|publicroll)\s+[^#\r\n]+#)([^\[\]{}<>@#\r\n]+)(\]\])")
OPENING = re.compile(r"@\w+\[|\[")


MONGOOSE_DESCRIPTION = "pf2e-animal-companions.AC-effects.json/entries/Effect: Mongoose Support Benefit/description"
MOLE_SUPPORT = "@UUID[Compendium.pf2e-animal-companions.AC-Support.Item.vvuB2kEzRYSs4IpH]"
MONGOOSE_SUPPORT = "@UUID[Compendium.pf2e-animal-companions.AC-Support.Item.D8uiA6qJN2NfxDjx]"


def data(path):
    def unique_keys(pairs):
        record = dict(pairs)
        if len(record) != len(pairs):
            raise ValueError(f"{path} zawiera powtórzony klucz")
        return record

    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)


def protected(text):
    """Zachowaj zagnieżdżone nawiasy, polecenia i obecność podpisu odsyłacza."""
    start = 0
    while match := OPENING.search(text, start):
        depth = 1
        end = match.end()
        while end < len(text) and depth:
            if text[end] == "[":
                depth += 1
            elif text[end] == "]":
                depth -= 1
            end += 1
        if depth:
            raise ValueError(f"Niedomknięte nawiasy przy {text[match.start():match.start()+48]}")
        token = text[match.start():end]
        yield ROLL.sub(r"\1\3", token), text.startswith("{", end)
        start = end


class TranslationTest(unittest.TestCase):
    def check_pair(self, source, target, key):
        self.assertIs(type(source), type(target), key)
        if isinstance(source, dict):
            self.assertEqual(source.keys(), target.keys(), key)
            for name in source:
                self.check_pair(source[name], target[name], f"{key}/{name}")
        elif isinstance(source, list):
            self.assertEqual(len(source), len(target), key)
            for index, value in enumerate(source):
                self.check_pair(value, target[index], f"{key}/{index}")
        elif isinstance(source, str):
            if source.strip():
                self.assertTrue(target.strip(), key)
            if KEY.fullmatch(source) or source.startswith("XDY DO_NOT_IMPORT "):
                self.assertEqual(source, target, key)
            self.assertEqual(HTML.findall(source), HTML.findall(target), key)
            self.assertEqual(GLYPH.findall(source), GLYPH.findall(target), key)
            self.assertEqual(Counter(VARIABLE.findall(source)), Counter(VARIABLE.findall(target)), key)
            # W Companion Compendia 7.8 efekt mangusty odsyła do kreta.
            # Po poprawieniu źródła EN zwykłe porównanie nadal obowiązuje.
            if key == MONGOOSE_DESCRIPTION:
                self.assertEqual(source.count(MOLE_SUPPORT) + source.count(MONGOOSE_SUPPORT), 1, key)
                source = source.replace(MOLE_SUPPORT, MONGOOSE_SUPPORT, 1)
            self.assertEqual(list(protected(source)), list(protected(target)), key)
            self.assertEqual(source.count("]"), target.count("]"), key)
            for old, new in zip(ROLL.finditer(source), ROLL.finditer(target), strict=True):
                self.assertTrue(new[2].strip(), key)
                self.assertNotEqual(old[2].strip(), new[2].strip(), key)
        else:
            self.assertEqual(source, target, key)

    def test_packs_and_dictionaries(self):
        for folder in (ROOT / "translation_addons/en/compendium", ROOT / "lang/en/modules"):
            for en in sorted(folder.glob("*.json")):
                with self.subTest(file=en.name):
                    pl = folder.parent.parent / "pl" / folder.name / en.name
                    source, target = data(en), data(pl)
                    self.assertEqual(source.get("mapping"), target.get("mapping"), en.name)
                    self.check_pair(source, target, en.name)
        self.check_pair(data(ROOT / "lang/en.json"), data(ROOT / "lang/pl.json"), "lang/pl.json")
        for pl in (ROOT / "lang/pl/modules").glob("*.json"):
            self.assertTrue(data(pl), pl.name)

    def test_mongoose_link_is_scoped(self):
        self.check_pair(MOLE_SUPPORT, MONGOOSE_SUPPORT, MONGOOSE_DESCRIPTION)
        self.check_pair(MONGOOSE_SUPPORT, MONGOOSE_SUPPORT, MONGOOSE_DESCRIPTION)
        for key in (MONGOOSE_DESCRIPTION.replace("Mongoose", "Mole"),
                    MONGOOSE_DESCRIPTION.replace("AC-effects", "other"),
                    MONGOOSE_DESCRIPTION.replace("/description", "/name")):
            with self.subTest(key=key), self.assertRaises(AssertionError):
                self.check_pair(MOLE_SUPPORT, MONGOOSE_SUPPORT, key)
        for wrong in (MOLE_SUPPORT, MONGOOSE_SUPPORT.replace("D8ui", "D8ux"), MONGOOSE_SUPPORT + MOLE_SUPPORT):
            with self.subTest(link=wrong), self.assertRaises(AssertionError):
                self.check_pair(MOLE_SUPPORT, wrong, MONGOOSE_DESCRIPTION)

    def test_mongoose_support_links_both_ways(self):
        folder = ROOT / "translation_addons/pl/compendium"
        effects = data(folder / "pf2e-animal-companions.AC-effects.json")["entries"]
        benefits = data(folder / "pf2e-animal-companions.AC-Support.json")["entries"]
        effect = effects["Effect: Mongoose Support Benefit"]
        benefit = benefits["Mongoose Support Benefit"]
        back = "@UUID[Compendium.pf2e-animal-companions.AC-effects.Item.PL26HLGEitQSAsWV]"
        self.assertIn(MONGOOSE_SUPPORT + "{" + benefit["name"] + "}", effect["description"])
        self.assertIn(back + "{" + effect["name"] + "}", benefit["description"])

    def test_automations_durations(self):
        entries = data(ROOT / "translation_addons/pl/compendium/pf2e-automations.effects.json")["entries"]
        # Czas trwania z system.duration w module. Dwie rozbieżności opisano w README.
        for key, duration in (("Effect: Fleeing for 1 minute", "1 rundę"),
                              ("Effect: Paralyzed for 4 round", "4 rundy")):
            for field in ("name", "description"):
                self.assertIn(duration, entries[key][field], f"{key}/{field}")

    def test_roll_labels_and_nested_brackets(self):
        self.assertEqual(list(protected("[[/r 1d4 #Recharge this activation]]")),
                         list(protected("[[/r 1d4 #Odnowienie tej aktywacji]]")))
        self.assertNotEqual(list(protected("@Damage[1d6[fire]]")),
                            list(protected("@Damage[1d6[ogień]]")))


if __name__ == "__main__":
    unittest.main()
