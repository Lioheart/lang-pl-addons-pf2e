"""Kontrola tłumaczeń dodatków bez instalacji Foundry, PF2e i Babele."""

import html
import json
import re
import unittest
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
HTML = re.compile(r"</?[a-zA-Z][\w-]*\b[^>]*>")
HTML_LABELS = {
    "Single Action": "Pojedyncza Akcja",
    "Two Actions": "Dwie Akcje",
    "Reaction": "Reakcja",
    "Buy Me a Coffee at ko-fi.com": "Postaw mi kawę w serwisie ko-fi.com",
}
LABEL_ATTRIBUTE = re.compile(r'(\s(?:title|aria-label|alt)=")([^"]*)"')
GLYPH = re.compile(r'<span\b[^>]*class="[^"]*(?:action-glyph|pf2-icon)[^"]*"[^>]*>.*?</span>', re.S)
VARIABLE = re.compile(r"(?<!\])\{[\w][\w.:\-|]*\}")
KEY = re.compile(r"(?:COMP|PF2E|PFPT|TRIGGERTROVE|pf2e-ranged-combat)\.[\w.-]+")
ROLL = re.compile(r"(\[\[/(?:r|roll|gmr|gmroll|br|blindroll|sr|selfroll|pr|publicroll)\s+[^#\r\n]+#)([^\[\]{}<>@#\r\n]+)(\]\])")
OPENING = re.compile(r"@\w+\[|\[")
ICU = re.compile(r"\{([\w.-]+),\s*(plural|select),")
BRANCH = re.compile(r"\s*(=?\w+)\s*\{")
COMMAND = re.compile(r"@(?:gain|lose)[\w]+")
LABEL_FILES = ("pf2e-summons-assistant.json", "pf2e-rpg-numbers.json")
OPEN_PARAGRAPHS = {
    "pf2e-alchemist-remaster-ducttape.json/ardt/healingVialChoiceDesc",
    "pf2e-trigger-trove.json/TRIGGERTROVE/TrickstersMirrors/Trigger/Description",
}
TROVE_MESSAGE = ("pf2e-trigger-animations-trove.json/pf2e-trigger-animations-trove/"
                 "module-settings/disable-trigger-enable-spam/message")
JSON_OBJECT = re.compile(r'\{"[^{}]*(?:\{[^{}]*\}[^{}]*)*\}')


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


def arguments(text):
    """W ICU tekst po selektorze, np. =1 {Bridge}, jest tłumaczalny."""
    if not ICU.search(text):
        return Counter(VARIABLE.findall(text))
    tokens, stack = [], []
    for brace in re.finditer(r"[{}#]", text):
        pos = brace.start()
        if brace[0] == "#":
            tokens.append("#")
        elif brace[0] == "}":
            stack.pop()
            tokens.append("}")
            start = pos + 1
        elif stack and stack[-1] == "format":
            branch = BRANCH.fullmatch(text, start, pos + 1)
            if not branch:
                raise ValueError(f"Niepoprawny wariant ICU w {text}")
            tokens.append(branch[1])
            stack.append("variant")
        elif fmt := ICU.match(text, pos):
            tokens.append(fmt.groups())
            stack.append("format")
            start = fmt.end()
        else:
            tokens.append(text[pos:text.index("}", pos)])
            stack.append("variable")
    if stack:
        raise ValueError(f"Niedomknięta instrukcja ICU w {text}")
    return tokens


def protected(text, *, labels=False):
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
        # Etykiety opcji i opis progów trudności. Zachowaj składnię i liczby.
        if labels and re.fullmatch(r"\[[^\W\d_][\w ,:<=]*\]", token):
            token = re.sub(r"[^\W\d_]+", "_", token)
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
            # Błędy domknięcia w trzech komunikatach źródłowych.
            if key in OPEN_PARAGRAPHS and source.count("<p>") == source.count("</p>") + 1:
                source += "</p>"
            if key == TROVE_MESSAGE:
                source = source.replace("<b>[Trigger Animation Trove (PF2e)]<b>",
                                        "<b>[Trigger Animation Trove (PF2e)]</b>")
            # Podpowiedzi i etykiety dla czytników ekranu muszą mieć dokładny polski odpowiednik.
            expected = LABEL_ATTRIBUTE.sub(
                lambda m: m[1] + HTML_LABELS.get(m[2], m[2]) + '"', source
            )
            self.assertEqual(HTML.findall(expected), HTML.findall(target), key)
            self.assertEqual(GLYPH.findall(expected), GLYPH.findall(target), key)
            self.assertEqual(arguments(source), arguments(target), key)
            self.assertEqual(Counter(COMMAND.findall(source)), Counter(COMMAND.findall(target)), key)
            self.assertEqual(JSON_OBJECT.findall(source), JSON_OBJECT.findall(target), key)
            # W Companion Compendia 7.8 efekt mangusty odsyła do kreta.
            # Po poprawieniu źródła EN zwykłe porównanie nadal obowiązuje.
            if key == MONGOOSE_DESCRIPTION:
                self.assertEqual(source.count(MOLE_SUPPORT) + source.count(MONGOOSE_SUPPORT), 1, key)
                source = source.replace(MOLE_SUPPORT, MONGOOSE_SUPPORT, 1)
            labels = key.split("/", 1)[0] in LABEL_FILES
            self.assertEqual(list(protected(source, labels=labels)), list(protected(target, labels=labels)), key)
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

    def test_ui_names_match_compendium_entries(self):
        """Porównaj nazwy tego samego obiektu w menu i w powiązanym kompendium."""
        for module, section, pack in (
            ("pf2e-kingmaker-tools", "campingActivities", "kingmaker-tools-journals"),
            ("pf2e-kingmaker-tools", "recipes", "kingmaker-tools-meal-effects"),
            ("pf2e-kingmaker-tools", "structures", "kingmaker-tools-structures"),
            ("pf2e-kineticists-companion", None, "items"),
        ):
            with self.subTest(module=module, section=section):
                en = data(ROOT / f"lang/en/modules/{module}.json")[module]
                pl = data(ROOT / f"lang/pl/modules/{module}.json")[module]
                if section:
                    en, pl = en[section], pl[section]
                entries = data(ROOT / f"translation_addons/pl/compendium/{module}.{pack}.json")["entries"]
                if section == "campingActivities":
                    entries = entries["Camping Activities"]["pages"]
                # W menu występują m.in. „&amp;” i inna wielkość liter niż w kluczach Babele.
                names = {html.unescape(label).casefold(): entry["name"] for label, entry in entries.items()}
                matched = 0
                for key, obj in en.items():
                    if not isinstance(obj, dict) or "name" not in obj:
                        continue
                    name = html.unescape(obj["name"]).casefold()
                    if name in names:
                        self.assertEqual(html.unescape(pl[key]["name"]), names[name], key)
                        matched += 1
                self.assertGreater(matched, 0)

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

    def test_workbench_table_keeps_lookup_name_and_translates_all_rolls(self):
        filename = "xdy-pf2e-workbench.xdy-internal-tables.json"
        en, pl = (data(ROOT / "translation_addons" / lang / "compendium" / filename)
                  ["entries"]["Workbench Adjectives"] for lang in ("en", "pl"))
        self.assertEqual(pl["name"], "Workbench Adjectives")
        self.assertEqual(set(pl["results"]), {f"{i}-{i}" for i in range(1, 1203)})
        for key, result in en["results"].items():
            self.assertNotEqual(result["description"], pl["results"][key]["description"], key)

    def test_roll_labels_and_nested_brackets(self):
        self.assertEqual(list(protected("[[/r 1d4 #Recharge this activation]]")),
                         list(protected("[[/r 1d4 #Odnowienie tej aktywacji]]")))
        self.assertNotEqual(list(protected("@Damage[1d6[fire]]")),
                            list(protected("@Damage[1d6[ogień]]")))

    def test_ui_labels_and_icu_preserve_commands(self):
        key = "pf2e-summons-assistant.json/example"
        self.check_pair("[House Rule] {actor}", "[Zasada domowa] {actor}", key)
        plural = "{count, plural, =1 {Bridge} other {# Bridges}} {name}"
        self.check_pair(plural, "{count, plural, =1 {most} other {# mostów}} {name}", key)
        for src, dst in [("@Check[flat]", "@Check[płaski]"), ("@gain1Food", "@gain1Żywność"),
                         ("{actor}", "{aktor}"), ("[DC: 40]", "[ST: 60]"),
                         (plural, plural.replace("count", "ile")), (plural, plural.replace("=1", "=2")),
                         (plural, plural.replace("#", "")), (plural, plural.replace("{name}", ""))]:
            with self.subTest(dst=dst), self.assertRaises(AssertionError):
                self.check_pair(src, dst, key)


if __name__ == "__main__":
    unittest.main()
