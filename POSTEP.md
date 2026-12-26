# Postęp tłumaczenia dodatków PF2e

## Korekta językowa i terminologiczna po aktualizacji

Kontrola automatyczna objęła **18 122 pola tekstowe w 129 plikach**. Wskazane rozbieżności sprawdzono w kontekście opisów i zasad gry. Punktem odniesienia były glosariusze, interfejs i kompendia z projektu `lang-pl-pf2e`. Dla Harrow Deck, Kingmaker i Tokens Characters brakowało lokalnych słowników EN, więc sprawdzono polskie teksty na podstawie kluczy i terminologii systemu.

| Zakres | Pliki | Pola tekstowe | Poprawione pola |
| --- | ---: | ---: | ---: |
| Interfejs modułu tłumaczenia i 31 dodatków | 32 | 8596 | 1373 |
| 79 kompendiów i 18 plików z nazwami folderów | 97 | 9526 | 89 |
| **Razem** | **129** | **18 122** | **1462** |

Zmiany w 41 plikach dotyczą m.in. nazw umiejętności królestwa, opisów stanów i testów stabilizacji, aktywacji reliktów oraz etykiet ikon akcji dla czytników ekranu. Poza tabelą poprawiono też trzy nazwy wyświetlane z [manifestu](module.json).

[Testy tłumaczeń](tests/test_translations.py) porównują m.in. 147 wspólnych nazw w interfejsie i kompendiach Kingmaker Tools oraz Kineticist’s Companion. Osobno sprawdzono ładowanie słowników przez Foundry i przetwarzanie przez Babele próby 1704 dokumentów z 21 kompendiów dodatków.

## Aktualizacja z 26 grudnia 2026 r.

[Wykaz 46 dodatków](translation_addons/README.md) zawiera wersje, zakresy zgodności i odsyłacze do słowników. W bieżącej synchronizacji są 34 moduły.

- **28 par słowników EN/PL** obejmuje 8322 pola tekstowe i jedną wartość innego typu. Dodano 25 par, w tym 8 dla nowych modułów. Zachowano trzy wcześniejsze słowniki PL bez bieżącego źródła EN.
- **79 kompendiów zawiera 3452 dokumenty**, w tym [sześć makr RPG Numbers](translation_addons/pl/compendium/pf2e-rpg-numbers.pf2e-rpg-numbers-macros.json) oraz [Zwinną Postać (CC)](translation_addons/pl/compendium/pf2e-animal-companions.AC-Evolution-Feats.json). Przetłumaczono też 1202 wyniki [tabeli Workbench](translation_addons/pl/compendium/xdy-pf2e-workbench.xdy-internal-tables.json) i dodano 18 plików z nazwami folderów.
- Sprawdzono strukturę par EN/PL, parametry, odsyłacze i ładowanie słowników przez mechanizm językowy Foundry 14.371. Próbna migracja 125 par odtworzyła wszystkie polskie wartości. Poprawiono m.in. opis obrażeń od min w Summons Assistant i opis progów rzadkości w Workbench.

## Wcześniejsza korekta z grudnia 2026 r.

Poniższe liczby i zaznaczenia dotyczą poprzedniego zestawu plików.

Sprawdzono **85 z 85** plików. Zaznaczenie oznacza redakcję językową i kontrolę techniczną. Przy trzech słownikach bez angielskiego źródła w repozytorium podstawą korekty były klucze, polskie teksty i terminologia PF2e.

W 78 kompendiach z 23 modułów sprawdzono łącznie 3445 dokumentów. Łączna liczba pól tekstowych w kompendiach i siedmiu plikach interfejsu wynosi 8622. Zmieniono 4417 z nich. Pole to pojedyncza wartość tekstowa, np. nazwa, opis lub tekst strony. Zliczenie pomija mapowania Babele.

Zasady obsługi rozbieżności źródłowych i nazwy techniczne opisano w [README](README.md#tłumaczenia).

### Interfejs modułu i słowniki dodatków (7 z 7)

- [x] [`pl.json`](lang/pl.json) · [EN](lang/en.json) · 67 pól · zmieniono 38 pól
- [x] [`pf2e-animist.json`](lang/pl/modules/pf2e-animist.json) · [EN](lang/en/modules/pf2e-animist.json) · 19 pól · zmieniono 2 pola
- [x] [`pf2e-award-xp.json`](lang/pl/modules/pf2e-award-xp.json) · [EN](lang/en/modules/pf2e-award-xp.json) · 32 pola · zmieniono 20 pól
- [x] [`pf2e-decks-harrow.json`](lang/pl/modules/pf2e-decks-harrow.json) · brak źródła EN w repozytorium · 66 pól · zmieniono 33 pola
- [x] [`pf2e-kingmaker.json`](lang/pl/modules/pf2e-kingmaker.json) · brak źródła EN w repozytorium · 104 pola · zmieniono 26 pól
- [x] [`pf2e-tokens-characters.json`](lang/pl/modules/pf2e-tokens-characters.json) · brak źródła EN w repozytorium · 37 pól · zmieniono 21 pól
- [x] [`wayfinder.json`](lang/pl/modules/wayfinder.json) · [EN](lang/en/modules/wayfinder.json) · 4 pola · zmieniono 4 pola

### Kompendia modułów (78 z 78)

- [x] [`kctg-2e.kctg-2e-armaments.json`](translation_addons/pl/compendium/kctg-2e.kctg-2e-armaments.json) · 109 dok. · zmieniono 128 pól
- [x] [`kctg-2e.kctg-2e.json`](translation_addons/pl/compendium/kctg-2e.kctg-2e.json) · 1067 dok. · zmieniono 1202 pola
- [x] [`pf2e-alchemist-remaster-ducttape.alchemist-duct-tape-items.json`](translation_addons/pl/compendium/pf2e-alchemist-remaster-ducttape.alchemist-duct-tape-items.json) · 9 dok. · zmieniono 20 pól
- [x] [`pf2e-alchemist-remaster-ducttape.alchemist-duct-tape-journal.json`](translation_addons/pl/compendium/pf2e-alchemist-remaster-ducttape.alchemist-duct-tape-journal.json) · 1 dok. · zmieniono 17 pól
- [x] [`pf2e-alchemist-remaster-ducttape.alchemist-duct-tape-macros.json`](translation_addons/pl/compendium/pf2e-alchemist-remaster-ducttape.alchemist-duct-tape-macros.json) · 9 dok. · zmieniono 7 pól
- [x] [`pf2e-animal-companions.AC-Advanced-Maneuvers.json`](translation_addons/pl/compendium/pf2e-animal-companions.AC-Advanced-Maneuvers.json) · 107 dok. · zmieniono 159 pól
- [x] [`pf2e-animal-companions.AC-Ancestries-and-Class.json`](translation_addons/pl/compendium/pf2e-animal-companions.AC-Ancestries-and-Class.json) · 111 dok. · zmieniono 128 pól
- [x] [`pf2e-animal-companions.AC-Construct-Breakthroughs.json`](translation_addons/pl/compendium/pf2e-animal-companions.AC-Construct-Breakthroughs.json) · 18 dok. · zmieniono 26 pól
- [x] [`pf2e-animal-companions.AC-Construct-Companions.json`](translation_addons/pl/compendium/pf2e-animal-companions.AC-Construct-Companions.json) · 7 dok. · zmieniono 10 pól
- [x] [`pf2e-animal-companions.AC-Eidolons.json`](translation_addons/pl/compendium/pf2e-animal-companions.AC-Eidolons.json) · 15 dok. · zmieniono 15 pól
- [x] [`pf2e-animal-companions.AC-Evolution-Feats.json`](translation_addons/pl/compendium/pf2e-animal-companions.AC-Evolution-Feats.json) · 34 dok. · zmieniono 39 pól · 1 etykieta rzutu
- [x] [`pf2e-animal-companions.AC-Feats.json`](translation_addons/pl/compendium/pf2e-animal-companions.AC-Feats.json) · 30 dok. · zmieniono 45 pól
- [x] [`pf2e-animal-companions.AC-Features.json`](translation_addons/pl/compendium/pf2e-animal-companions.AC-Features.json) · 136 dok. · zmieniono 155 pól · 4 etykiety rzutów
- [x] [`pf2e-animal-companions.AC-Followers.json`](translation_addons/pl/compendium/pf2e-animal-companions.AC-Followers.json) · 10 dok. · zmieniono 16 pól
- [x] [`pf2e-animal-companions.AC-Support.json`](translation_addons/pl/compendium/pf2e-animal-companions.AC-Support.json) · 107 dok. · zmieniono 214 pól
- [x] [`pf2e-animal-companions.AC-effects.json`](translation_addons/pl/compendium/pf2e-animal-companions.AC-effects.json) · 94 dok. · zmieniono 208 pól
- [x] [`pf2e-animist.effects.json`](translation_addons/pl/compendium/pf2e-animist.effects.json) · 10 dok. · zmieniono 12 pól
- [x] [`pf2e-automations.actions.json`](translation_addons/pl/compendium/pf2e-automations.actions.json) · 1 dok. · zmieniono 1 pole
- [x] [`pf2e-automations.effects.json`](translation_addons/pl/compendium/pf2e-automations.effects.json) · 182 dok. · zmieniono 110 pól · 1 etykieta rzutu
- [x] [`pf2e-automations.equipment.json`](translation_addons/pl/compendium/pf2e-automations.equipment.json) · 5 dok. · zmieniono 1 pole
- [x] [`pf2e-bestiary-tracking.pf2e-bestiary-tracking-macros.json`](translation_addons/pl/compendium/pf2e-bestiary-tracking.pf2e-bestiary-tracking-macros.json) · 7 dok. · zmieniono 1 pole
- [x] [`pf2e-flatcheck-helper.Effects.json`](translation_addons/pl/compendium/pf2e-flatcheck-helper.Effects.json) · 3 dok. · bez zmian
- [x] [`pf2e-initiative-effect.initiative-effect.json`](translation_addons/pl/compendium/pf2e-initiative-effect.initiative-effect.json) · 2 dok. · zmieniono 2 pola
- [x] [`pf2e-item-activations.item-activations-effects.json`](translation_addons/pl/compendium/pf2e-item-activations.item-activations-effects.json) · 9 dok. · zmieniono 13 pól
- [x] [`pf2e-item-activations.item-activations.json`](translation_addons/pl/compendium/pf2e-item-activations.item-activations.json) · 27 dok. · zmieniono 30 pól
- [x] [`pf2e-jb2a-macros.Macros.json`](translation_addons/pl/compendium/pf2e-jb2a-macros.Macros.json) · 63 dok. · zmieniono 10 pól
- [x] [`pf2e-jb2a-macros.pf2e-actions.json`](translation_addons/pl/compendium/pf2e-jb2a-macros.pf2e-actions.json) · 10 dok. · zmieniono 8 pól
- [x] [`pf2e-jb2a-macros.pf2e-actors.json`](translation_addons/pl/compendium/pf2e-jb2a-macros.pf2e-actors.json) · 1 dok. · zmieniono 1 pole
- [x] [`pf2e-kineticists-companion.actors.json`](translation_addons/pl/compendium/pf2e-kineticists-companion.actors.json) · 2 dok. · zmieniono 1 pole
- [x] [`pf2e-kineticists-companion.items.json`](translation_addons/pl/compendium/pf2e-kineticists-companion.items.json) · 17 dok. · zmieniono 24 pola
- [x] [`pf2e-kingmaker-tools.kingmaker-tools-camping-effects.json`](translation_addons/pl/compendium/pf2e-kingmaker-tools.kingmaker-tools-camping-effects.json) · 23 dok. · zmieniono 34 pola
- [x] [`pf2e-kingmaker-tools.kingmaker-tools-journals.json`](translation_addons/pl/compendium/pf2e-kingmaker-tools.kingmaker-tools-journals.json) · 7 dok. · zmieniono 87 pól
- [x] [`pf2e-kingmaker-tools.kingmaker-tools-macros.json`](translation_addons/pl/compendium/pf2e-kingmaker-tools.kingmaker-tools-macros.json) · 19 dok. · zmieniono 17 pól
- [x] [`pf2e-kingmaker-tools.kingmaker-tools-meal-effects.json`](translation_addons/pl/compendium/pf2e-kingmaker-tools.kingmaker-tools-meal-effects.json) · 167 dok. · zmieniono 325 pól
- [x] [`pf2e-kingmaker-tools.kingmaker-tools-random-encounters.json`](translation_addons/pl/compendium/pf2e-kingmaker-tools.kingmaker-tools-random-encounters.json) · 20 dok. · zmieniono 76 pól
- [x] [`pf2e-kingmaker-tools.kingmaker-tools-rolltables.json`](translation_addons/pl/compendium/pf2e-kingmaker-tools.kingmaker-tools-rolltables.json) · 3 dok. · bez zmian
- [x] [`pf2e-kingmaker-tools.kingmaker-tools-structures.json`](translation_addons/pl/compendium/pf2e-kingmaker-tools.kingmaker-tools-structures.json) · 101 dok. · zmieniono 216 pól
- [x] [`pf2e-kingmaker-tools.kingmaker-tools-weather-effects.json`](translation_addons/pl/compendium/pf2e-kingmaker-tools.kingmaker-tools-weather-effects.json) · 4 dok. · zmieniono 9 pól
- [x] [`pf2e-macros.effects.json`](translation_addons/pl/compendium/pf2e-macros.effects.json) · 11 dok. · zmieniono 8 pól
- [x] [`pf2e-macros.macros.json`](translation_addons/pl/compendium/pf2e-macros.macros.json) · 44 dok. · zmieniono 16 pól
- [x] [`pf2e-playtest-data.rr-playtest-actions.json`](translation_addons/pl/compendium/pf2e-playtest-data.rr-playtest-actions.json) · 11 dok. · zmieniono 10 pól
- [x] [`pf2e-playtest-data.rr-playtest-class-feats.json`](translation_addons/pl/compendium/pf2e-playtest-data.rr-playtest-class-feats.json) · 91 dok. · zmieniono 30 pól
- [x] [`pf2e-playtest-data.rr-playtest-class-features.json`](translation_addons/pl/compendium/pf2e-playtest-data.rr-playtest-class-features.json) · 38 dok. · zmieniono 20 pól
- [x] [`pf2e-playtest-data.rr-playtest-classes.json`](translation_addons/pl/compendium/pf2e-playtest-data.rr-playtest-classes.json) · 2 dok. · zmieniono 3 pola
- [x] [`pf2e-playtest-data.rr-playtest-effects.json`](translation_addons/pl/compendium/pf2e-playtest-data.rr-playtest-effects.json) · 18 dok. · zmieniono 6 pól
- [x] [`pf2e-playtest-data.rr-playtest-journals.json`](translation_addons/pl/compendium/pf2e-playtest-data.rr-playtest-journals.json) · 1 dok. · zmieniono 3 pola
- [x] [`pf2e-ranged-combat.effects.json`](translation_addons/pl/compendium/pf2e-ranged-combat.effects.json) · 14 dok. · zmieniono 11 pól
- [x] [`pf2e-ranged-combat.feats.json`](translation_addons/pl/compendium/pf2e-ranged-combat.feats.json) · 2 dok. · zmieniono 2 pola
- [x] [`pf2e-ranged-combat.macros.json`](translation_addons/pl/compendium/pf2e-ranged-combat.macros.json) · 15 dok. · zmieniono 6 pól
- [x] [`pf2e-reaction.reaction-effects.json`](translation_addons/pl/compendium/pf2e-reaction.reaction-effects.json) · 4 dok. · zmieniono 4 pola
- [x] [`pf2e-relics.relic-effects.json`](translation_addons/pl/compendium/pf2e-relics.relic-effects.json) · 30 dok. · zmieniono 37 pól
- [x] [`pf2e-relics.relic-examples.json`](translation_addons/pl/compendium/pf2e-relics.relic-examples.json) · 4 dok. · zmieniono 8 pól
- [x] [`pf2e-relics.relic-gifts.json`](translation_addons/pl/compendium/pf2e-relics.relic-gifts.json) · 124 dok. · zmieniono 151 pól · 5 etykiet rzutów
- [x] [`pf2e-relics.relic-journals.json`](translation_addons/pl/compendium/pf2e-relics.relic-journals.json) · 4 dok. · zmieniono 22 pola
- [x] [`pf2e-relics.relic-macros.json`](translation_addons/pl/compendium/pf2e-relics.relic-macros.json) · 1 dok. · bez zmian
- [x] [`pf2e-specific-familiars.specific-familiars-abilities.json`](translation_addons/pl/compendium/pf2e-specific-familiars.specific-familiars-abilities.json) · 37 dok. · zmieniono 35 pól
- [x] [`pf2e-specific-familiars.specific-familiars-actions.json`](translation_addons/pl/compendium/pf2e-specific-familiars.specific-familiars-actions.json) · 27 dok. · zmieniono 35 pól
- [x] [`pf2e-specific-familiars.specific-familiars-effects.json`](translation_addons/pl/compendium/pf2e-specific-familiars.specific-familiars-effects.json) · 24 dok. · zmieniono 26 pól
- [x] [`pf2e-specific-familiars.specific-familiars-equipments.json`](translation_addons/pl/compendium/pf2e-specific-familiars.specific-familiars-equipments.json) · 7 dok. · zmieniono 10 pól
- [x] [`pf2e-specific-familiars.specific-familiars-feats.json`](translation_addons/pl/compendium/pf2e-specific-familiars.specific-familiars-feats.json) · 1 dok. · zmieniono 3 pola
- [x] [`pf2e-specific-familiars.specific-familiars.json`](translation_addons/pl/compendium/pf2e-specific-familiars.specific-familiars.json) · 51 dok. · zmieniono 55 pól
- [x] [`pf2e-summons-assistant.pf2e-summons-assistant-actors.json`](translation_addons/pl/compendium/pf2e-summons-assistant.pf2e-summons-assistant-actors.json) · 79 dok. · zmieniono 247 pól · 1 etykieta rzutu
- [x] [`pf2e-summons-assistant.pf2e-summons-assistant-items.json`](translation_addons/pl/compendium/pf2e-summons-assistant.pf2e-summons-assistant-items.json) · 29 dok. · zmieniono 44 pola
- [x] [`pf2e-summons-assistant.summons-assistant-macros.json`](translation_addons/pl/compendium/pf2e-summons-assistant.summons-assistant-macros.json) · 3 dok. · zmieniono 3 pola
- [x] [`pf2e-summons-helper.summons-actors.json`](translation_addons/pl/compendium/pf2e-summons-helper.summons-actors.json) · 1 dok. · bez zmian
- [x] [`pf2e-summons-helper.summons-effect.json`](translation_addons/pl/compendium/pf2e-summons-helper.summons-effect.json) · 1 dok. · zmieniono 1 pole
- [x] [`pf2e-summons-helper.summons-macros.json`](translation_addons/pl/compendium/pf2e-summons-helper.summons-macros.json) · 1 dok. · zmieniono 1 pole
- [x] [`pf2e-thaum-vuln.mysurvives-thaumaturge-macros.json`](translation_addons/pl/compendium/pf2e-thaum-vuln.mysurvives-thaumaturge-macros.json) · 13 dok. · zmieniono 4 pola
- [x] [`pf2e-thaum-vuln.thaumaturge-effects.json`](translation_addons/pl/compendium/pf2e-thaum-vuln.thaumaturge-effects.json) · 40 dok. · zmieniono 71 pól
- [x] [`pf2e-trigger-trove.auxiliary-items.json`](translation_addons/pl/compendium/pf2e-trigger-trove.auxiliary-items.json) · 10 dok. · zmieniono 11 pól
- [x] [`pf2e-trigger-trove.trigger-macros.json`](translation_addons/pl/compendium/pf2e-trigger-trove.trigger-macros.json) · 1 dok. · bez zmian
- [x] [`xdy-pf2e-workbench.asymonous-benefactor-macros-internal.json`](translation_addons/pl/compendium/xdy-pf2e-workbench.asymonous-benefactor-macros-internal.json) · 63 dok. · bez zmian
- [x] [`xdy-pf2e-workbench.asymonous-benefactor-macros.json`](translation_addons/pl/compendium/xdy-pf2e-workbench.asymonous-benefactor-macros.json) · 63 dok. · zmieniono 8 pól
- [x] [`xdy-pf2e-workbench.xdy-customizable-macros.json`](translation_addons/pl/compendium/xdy-pf2e-workbench.xdy-customizable-macros.json) · 5 dok. · bez zmian
- [x] [`xdy-pf2e-workbench.xdy-internal-tables.json`](translation_addons/pl/compendium/xdy-pf2e-workbench.xdy-internal-tables.json) · 1 dok. · bez zmian
- [x] [`xdy-pf2e-workbench.xdy-internal-utility-macros.json`](translation_addons/pl/compendium/xdy-pf2e-workbench.xdy-internal-utility-macros.json) · 2 dok. · bez zmian
- [x] [`xdy-pf2e-workbench.xdy-pf2e-workbench-items.json`](translation_addons/pl/compendium/xdy-pf2e-workbench.xdy-pf2e-workbench-items.json) · 21 dok. · zmieniono 13 pól
- [x] [`xdy-pf2e-workbench.xdy-pf2e-workbench-macros.json`](translation_addons/pl/compendium/xdy-pf2e-workbench.xdy-pf2e-workbench-macros.json) · 4 dok. · zmieniono 2 pola
