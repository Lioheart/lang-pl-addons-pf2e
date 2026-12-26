# Dodatki PF2e – wersje i zakres tłumaczenia

**26 grudnia 2026 r.** Punktem odniesienia jest [Foundry 14.371 i PF2e 8.7.2](https://foundryvtt.com/packages/pf2e). To najnowsze [stabilne wydanie systemu](https://github.com/foundryvtt/pf2e/releases/tag/pf2e-8.7.2) znalezione podczas sprawdzania. Z 11 wskazanych pozycji Summons Assistant był już w zestawie 36 modułów. Łącznie sprawdzono 46 różnych dodatków.

- **39 modułów** ma deklarację zgodności z Foundry 14. Siedem ma potwierdzenie tylko dla wcześniejszych generacji. Cztery pozycje z deklaracją v14 pominięto, a PF2e Assistant nie udostępnia słownika ani kompendiów.
- **34 moduły** są w [aktywnej synchronizacji](modules.json). Dla 18 są dostępne interfejs i paczki, dla 10 tylko interfejs, dla 6 tylko paczki. Jest 28 par słowników EN/PL z 8322 polami tekstowymi, 79 kompendiów z 3452 dokumentami i 18 dodatkowych plików z nazwami folderów.
- **31 słowników PL** jest zarejestrowanych w [module.json](../module.json). W tej liczbie są trzy zachowane przekłady bez aktualnego odpowiednika EN.

## Jak odczytać wyniki

Nazwa prowadzi do katalogu Foundry. Kliknięcie wersji otwiera wydanie autora lub jego manifest, jeśli jest dostępny. Gdy katalog wskazuje starsze wydanie, podano nowsze publiczne źródło autora. Wersja w kodzie przed zbudowaniem paczki bywa zastępowana podczas publikacji.

**V14** oznacza, że deklaracja autora obejmuje generację 14 i znane ograniczenia dopuszczają 14.371. „Brak” oznacza brak potwierdzenia dla v14. Liczba obok to `compatibility.verified`. Zgodnie z [opisem manifestów Foundry](https://foundryvtt.com/article/module-development/) pole `verified` określa wersję sprawdzoną przez autora. Granice wyznaczają `minimum` i `maximum`.

**PF2e** podaje minimum i wersję sprawdzoną przez autora dla tego systemu. W żadnym z 34 aktywnych źródeł zakres nie wyklucza 8.7.2. Tylko Drag Attach wskazuje dokładnie 8.7.2 jako sprawdzoną wersję. „Bez wersji” oznacza system PF2e bez numeru, „ogólny” oznacza brak ograniczenia do konkretnego systemu. Zgodność całego zestawu w świecie gry, łącznie z zależnościami, pozostaje nieprzetestowana.

**UI PL** podaje liczbę pól tekstowych i odsyła do słownika. **Paczki** to liczba [polskich kompendiów](pl/compendium) bez plików nazw folderów. Kreska oznacza brak danego rodzaju danych w bieżącym eksporcie. W przypadku dodatków wyłączonych nie przesądza o zawartości ich archiwów.

## Pierwotne 36 modułów

| Moduł | Wersja | V14 · verified | PF2e min. / verified | UI PL | Paczki | Stan |
|---|---|---|---|---:|---:|---|
| [Kris’s Compendium of Trade Goods](https://foundryvtt.com/packages/kctg-2e) | [1.34.0](https://github.com/kristkos/KCTG-2e/releases/tag/1.34.0) | tak · 14.363 | paczki PF2e | — | 2 | aktualizacja |
| [Alchemist Remaster Duct Tape](https://foundryvtt.com/packages/pf2e-alchemist-remaster-ducttape) | [14.3.2](https://github.com/thejoester/pf2e-alchemist-remaster-ducttape/releases/tag/14.3.2) | tak · 14 | 7.4.0 / 7.5.1 | [292](../lang/pl/modules/pf2e-alchemist-remaster-ducttape.json) | 3 | aktualizacja |
| [Companion Compendia](https://foundryvtt.com/packages/pf2e-animal-companions) | [7.8.1](https://github.com/TikaelSol/PF2e-Animal-Companions/releases/tag/v7.8.1) | tak · 14 | 7.7 / — | [84](../lang/pl/modules/pf2e-animal-companions.json) | 11 | aktualizacja |
| [Animist](https://foundryvtt.com/packages/pf2e-animist) | [0.3.1](https://github.com/reyzor1991/pf2e-animist/blob/master/module.json) | tak · 14.360 | 8.0.2 / 8.0.2 | [19](../lang/pl/modules/pf2e-animist.json) | 1 | aktualizacja |
| [Automations](https://foundryvtt.com/packages/pf2e-automations) | [1.4.13](https://github.com/reyzor1991/pf2e-automations/releases/tag/1.4.13) | tak · 14.360 | 8.0.2 / 8.0.2 | [91](../lang/pl/modules/pf2e-automations.json) | 3 | aktualizacja |
| [Bestiary Tracking](https://foundryvtt.com/packages/pf2e-bestiary-tracking) | [1.3.10](https://github.com/WBHarry/pf2e-bestiary-tracking/releases/tag/1.3.10) | tak · 14.368 | 7.1.0 / 8.5.1 | [513](../lang/pl/modules/pf2e-bestiary-tracking.json) | 1 | aktualizacja |
| [Utility Buttons](https://foundryvtt.com/packages/pf2e-flatcheck-helper) | [0.22.0](https://github.com/oWave/pf2e-flatcheck-helper/releases/tag/0.22.0) | tak · 14 | 8.1.0 / — | [153](../lang/pl/modules/pf2e-flatcheck-helper.json) | 1 | aktualizacja |
| [Initiative Effect](https://foundryvtt.com/packages/pf2e-initiative-effect) | [0.4.0](https://github.com/reyzor1991/pf2e-initiative-effect/releases/tag/0.4.0) | tak · 14.360 | 8.0.2 / 8.0.2 | — | 1 | aktualizacja |
| [Item Activations](https://foundryvtt.com/packages/pf2e-item-activations) | [14.3.3](https://github.com/ChasarooniZ/pf2e-item-activations/releases/tag/14.3.3) | tak · 14 | 7.0.0 / — | [84](../lang/pl/modules/pf2e-item-activations.json) | 2 | aktualizacja |
| [Animation Macros](https://foundryvtt.com/packages/pf2e-jb2a-macros) | [2.20.3](https://github.com/MrVauxs/pf2e-jb2a-macros/releases/tag/2.20.3) | tak · 14 | 5.0.1 / — | [85](../lang/pl/modules/pf2e-jb2a-macros.json) | 3 | aktualizacja |
| [Kineticist's Companion](https://foundryvtt.com/packages/pf2e-kineticists-companion) | [2.1.3](https://github.com/JDCalvert/pf2e-kineticists-companion/releases/tag/2.1.3) | tak · 14 | bez wersji | [52](../lang/pl/modules/pf2e-kineticists-companion.json) | 2 | aktualizacja |
| [Kingmaker Tools · Kingdom Building, Camping & Weather](https://foundryvtt.com/packages/pf2e-kingmaker-tools) | [6.4.1](https://github.com/BernhardPosselt/pf2e-kingmaker-tools/releases/tag/6.4.1) | tak · 14 | 7.5.0 / — | [2888](../lang/pl/modules/pf2e-kingmaker-tools.json) | 8 | aktualizacja |
| [Macros](https://foundryvtt.com/packages/pf2e-macros) | [1.1.12](https://github.com/reyzor1991/pf2e-macros/blob/master/module.json) | tak · 14.370 | 5.3.2 / 8.7.0 | — | 2 | aktualizacja |
| [Playtest Data](https://foundryvtt.com/packages/pf2e-playtest-data) | [7.1](https://github.com/TikaelSol/pf2e-playtest-data/releases/tag/v7.1) | tak · 14.361 | 8.5 / 8.5 | [50](../lang/pl/modules/pf2e-playtest-data.json) | 6 | aktualizacja |
| [Ranged Combat](https://foundryvtt.com/packages/pf2e-ranged-combat) | [8.0.9](https://github.com/JDCalvert/FVTT-PF2e-Ranged-Combat/releases/tag/8.0.9) | tak · 14 | bez wersji | [208](../lang/pl/modules/pf2e-ranged-combat.json) | 3 | aktualizacja |
| [Reaction Checker](https://foundryvtt.com/packages/pf2e-reaction) | [1.4.4](https://github.com/reyzor1991/foundry-vtt-pf2e-reaction/releases/tag/1.4.4) | tak · 14.360 | 8.0.2 / 8.0.2 | [77](../lang/pl/modules/pf2e-reaction.json) | 1 | aktualizacja |
| [Relics](https://foundryvtt.com/packages/pf2e-relics) | [1.5.1](https://github.com/TheErikkuBlade/pf2e-relics/releases/tag/1.5.1) | tak · 14 | bez wersji | — | 5 | aktualizacja |
| [Specific Familiars](https://foundryvtt.com/packages/pf2e-specific-familiars) | [14.4.1](https://github.com/Suldrun45/pf2e-specific-familiars/releases/tag/v14.4.1) | tak · 14 | 6.3.0 / 8.3.0 | — | 6 | aktualizacja |
| [Summons Assistant & Thrall Handler](https://foundryvtt.com/packages/pf2e-summons-assistant) | [2.22.1](https://github.com/ChasarooniZ/pf2e-summons-assistant/releases/tag/2.22.1) | tak · 14 | bez wersji | [129](../lang/pl/modules/pf2e-summons-assistant.json) | 3 | aktualizacja |
| [Summons Helper](https://foundryvtt.com/packages/pf2e-summons-helper) | [1.1.1](https://github.com/reyzor1991/pf2e-summons-helper/blob/master/module.json) | tak · 14.360 | 8.0.2 / 8.0.2 | — | 3 | aktualizacja |
| [Exploit Vulnerability](https://foundryvtt.com/packages/pf2e-thaum-vuln) | [2.1.2](https://github.com/mysurvive/pf2e-thaum-vuln/releases/tag/2.1.2) | tak · 14.363 | 8.0.0 / 8.1.2 | [187](../lang/pl/modules/pf2e-thaum-vuln.json) | 2 | aktualizacja |
| [Trigger Trove](https://foundryvtt.com/packages/pf2e-trigger-trove) | [2.6.1](https://github.com/pedrogrullada/pf2e-trigger-trove/releases/tag/2.6.1) | tak · 14 | bez wersji | [172](../lang/pl/modules/pf2e-trigger-trove.json) | 2 | aktualizacja |
| [Workbench](https://foundryvtt.com/packages/xdy-pf2e-workbench) | [7.7.6](https://github.com/xdy/xdy-pf2e-workbench/releases/tag/v7.7.6) | tak · 14.365 | 8.4.1 / — | [640](../lang/pl/modules/xdy-pf2e-workbench.json) | 7 | aktualizacja |
| [Award XP](https://foundryvtt.com/packages/pf2e-award-xp) | [1.0.11](https://github.com/jsavko/pf2e-award-xp/releases/tag/1.0.11) | tak · 14 | bez wersji | [32](../lang/pl/modules/pf2e-award-xp.json) | — | aktualizacja |
| [Wayfinder](https://foundryvtt.com/packages/wayfinder) | [14.1.3](https://github.com/7H3LaughingMan/wayfinder/releases/tag/v14.1.3) | tak · 14 | ogólny | [4](../lang/pl/modules/wayfinder.json) | — | aktualizacja |
| [RPG Numbers & More](https://foundryvtt.com/packages/pf2e-rpg-numbers) | [14.1.8](https://github.com/ChasarooniZ/pf2e-rpg-numbers/releases/tag/14.1.8) | tak · 14 | 7.11.0 / 7.11.0 | [415](../lang/pl/modules/pf2e-rpg-numbers.json) | 1 | aktualizacja |
| [Assistant](https://foundryvtt.com/packages/pf2e-assistant) | [8.1.2](https://github.com/7H3LaughingMan/pf2e-assistant/releases/tag/v8.1.2) | tak · 14.361 | 8.1.2 / — | — | — | brak EN i paczek |
| [Elemental Ammunition for Pf2e](https://foundryvtt.com/packages/elemental-ammunition-for-pf2e) | [12.0.6](https://github.com/jmerlin-nerd/elemental-ammunition-for-pf2e/releases/tag/v12.0.6) | brak · 12 | paczki PF2e | — | — | bez v14 |
| [Hopefinder for Pathfinder 2e](https://foundryvtt.com/packages/hopefinder) | [1.1](https://github.com/TikaelSol/hopefinder/releases/tag/v1.1) | brak · 13 | 7.0 / — | — | — | bez v14 |
| [Action Support](https://foundryvtt.com/packages/pf2e-action-support) | [0.4.1](https://github.com/reyzor1991/foundry-vtt-pf2e-action-support/releases/tag/0.4.1) | brak · 12.328 | 5.0.2 / 6.0.4 | — | — | bez v14 |
| [Exploration Effects](https://foundryvtt.com/packages/pf2e-exploration-effects) | [3.0.2](https://github.com/silvative/pf2e-exploration-effects/releases/tag/release-3.0.2) | brak · 11 | paczki PF2e | — | — | bez v14 |
| [Variant Cantrips](https://foundryvtt.com/packages/pf2e-variant-cantrips) | [1.0.1](https://github.com/FreedomIronbullet/pf2e-variant-cantrips/releases/tag/1.0.1) | brak · 12.343 | bez wersji | — | — | bez v14 |
| [Prisha's Precious Projectiles](https://foundryvtt.com/packages/prishas-precious-projectiles) | [2.0.0](https://github.com/johncarney/prishas-precious-projectiles/releases/tag/2.0.0) | brak · 13.347 | 6.12.4 / 7.4.2 | — | — | bez v14 |
| [Pathfinder: Harrow Deck](https://foundryvtt.com/packages/pf2e-decks-harrow) | 1.2.2 | brak · 13 | brak danych | [stare PL](../lang/pl/modules/pf2e-decks-harrow.json) | — | bez v14 |
| [Pathfinder: Kingmaker](https://foundryvtt.com/packages/pf2e-kingmaker) | 2.4.0 | tak · 14 | brak danych | [stare PL](../lang/pl/modules/pf2e-kingmaker.json) | — | pominięty |
| [Tokens · Character Gallery](https://foundryvtt.com/packages/pf2e-tokens-characters) | 1.3.0 | tak · 14 | brak danych | [stare PL](../lang/pl/modules/pf2e-tokens-characters.json) | — | pominięty |

## Dziesięć dodatkowych modułów

Summons Assistant 2.22.1 jest w poprzedniej tabeli. Do jego trzech kompendiów dołączono słownik z 129 tekstami. Trigger Trove i Trigger Animation Trove to odrębne moduły.

| Moduł | Wersja | V14 · verified | PF2e min. / verified | UI PL | Paczki | Stan |
|---|---|---|---|---:|---:|---|
| [Stealthy](https://foundryvtt.com/packages/pf2e-stealthy) | [1.8.1](https://github.com/Eligarf/pf2e-stealthy/releases/tag/v1.8.1) | tak · 14 | — / 8.7 | [160](../lang/pl/modules/pf2e-stealthy.json) | — | dodano |
| [Subsystem Helper](https://foundryvtt.com/packages/pf2e-subsystem-helper) | [1.7.0](https://github.com/digitalshadowhawk/pf2e-subsystem-helper/releases/tag/1.7.0) | tak · 14.371 | bez wersji | [372](../lang/pl/modules/pf2e-subsystem-helper.json) | — | dodano |
| [Trigger Animations](https://foundryvtt.com/packages/trigger-animations) | [1.1.4](https://github.com/MrVauxs/trigger-animations/releases/tag/1.1.4) | tak · 14 | ogólny | [1452](../lang/pl/modules/trigger-animations.json) | — | dodano |
| [Trigger Animation Trove](https://foundryvtt.com/packages/pf2e-trigger-animations-trove) | [1.2.0](https://github.com/ChasarooniZ/trigger-animations-trove/releases/tag/1.2.0) | tak · 14 | bez wersji | [27](../lang/pl/modules/pf2e-trigger-animations-trove.json) | — | dodano |
| [Unified Spellbook](https://foundryvtt.com/packages/pf2e-unified-spellbook) | [2.7.0](https://github.com/Rowiz49/pf2e-unified-spellbook/releases/tag/2.7.0) | tak · 14 | 7.8.0 / 8.0.0 | [60](../lang/pl/modules/pf2e-unified-spellbook.json) | — | dodano |
| [Drag Attach](https://foundryvtt.com/packages/pf2e-drag-attach) | [0.7](https://github.com/Cuingamehtar/fvtt-pf2e-drag-attach/releases/tag/0.7) | tak · 14.371 | 7.12.0 / **8.7.2** | [9](../lang/pl/modules/pf2e-drag-attach.json) | — | dodano |
| [Phil’s PF2e Action Colours](https://foundryvtt.com/packages/phils-pf2e-action-colours) | [4.2.0](https://github.com/PhilsModules/phils-pf2e-action-colours/releases/tag/v4.2.0) | tak · 14 | ogólny | [26](../lang/pl/modules/phils-pf2e-action-colours.json) | — | dodano |
| [Shop Generator](https://foundryvtt.com/packages/pf2e-shop-generator) | [0.1.3](https://github.com/almagest/pf2e-shop-generator/releases/tag/0.1.3) | tak · 14.360 | 7.8.0 / — | [41](../lang/pl/modules/pf2e-shop-generator.json) | — | dodano |
| [Talisman Manager](https://foundryvtt.com/packages/pf2e-talisman-manager) | 1.2.0 | tak · 14.368 | brak danych | — | — | pominięty |
| [Counteract Assistant](https://foundryvtt.com/packages/pf2e-counteract-assistant) | 1.1.2 | tak · 14.368 | brak danych | — | — | pominięty |

## Rozbieżności i zależności

- **[Shop Generator 0.1.3](https://github.com/almagest/pf2e-shop-generator/blob/0.1.3/module.json)** wymaga Foundry od 14.360 oraz PF2e Toolbelt z Better Merchant. [Wpis w katalogu](https://foundryvtt.com/packages/pf2e-shop-generator) dotyczy 0.1.0 dla v13.
- **[Drag Attach 0.7](https://github.com/Cuingamehtar/fvtt-pf2e-drag-attach/blob/0.7/module.json)** wskazuje Foundry 14.371 i PF2e 8.7.2. W katalogu jest 0.6.
- **[Phil’s PF2e Action Colours](https://github.com/PhilsModules/phils-pf2e-action-colours/releases/tag/v4.2.0)** ma wydanie 4.2.0 i wymaga libWrapper. W katalogu widnieje 1.6.3, a w [manifeście źródłowym tego tagu](https://github.com/PhilsModules/phils-pf2e-action-colours/blob/v4.2.0/module.json) nadal 1.7.0. Przekład obejmuje wszystkie 26 tekstów z [pliku EN w tagu](https://github.com/PhilsModules/phils-pf2e-action-colours/blob/v4.2.0/languages/en.json). Zawartość gotowego ZIP wymaga osobnego porównania.
- Wpisy Foundry dla Animist, Automations, Reaction Checker i Action Support pokazują odpowiednio 0.3.0, 1.4.12, 1.4.3 i 0.3.0. Tabela uwzględnia źródła autorów. Dla Macros manifest wskazuje 14.370, a katalog 14.361. W Variant Cantrips katalog doprecyzowuje generację 12 do 12.343.
- [Stealthy](https://github.com/Eligarf/pf2e-stealthy/blob/v1.8.1/module.json) wymaga libWrapper i socketlib. [Trigger Animations](https://github.com/MrVauxs/trigger-animations/blob/1.1.4/module.json) wymaga Trigger Engine od 1.38.0 oraz Sequencera od 4.3.1. [Trigger Animation Trove](https://github.com/ChasarooniZ/trigger-animations-trove/blob/1.2.0/module.json) wymaga też Trigger Animations od 1.0.2.
- [RPG Numbers 14.1.8](https://github.com/ChasarooniZ/pf2e-rpg-numbers/releases/tag/14.1.8) wymaga Sequencera i Genga. W drzewie źródeł brakuje pliku `MANIFEST-000192` wskazanego przez `CURRENT`. Nazwy sześciu makr i folderu pochodzą z [oryginalnych dokumentów JSON](https://github.com/ChasarooniZ/pf2e-rpg-numbers/tree/14.1.8/packs/pf2e-rpg-numbers-macros/_source). Samo tłumaczenie nie naprawia bazy danych zainstalowanego dodatku.
- Zachowano wcześniejsze słowniki Harrow Deck, Kingmaker i Tokens Characters. Kingmaker Tools jest osobnym dodatkiem. Pominiętych pozycji nie pobiera się automatycznie.

## Pochodzenie danych

Porównano katalog Foundry, opublikowane wydania i manifesty źródłowe. Podstawą danych EN są pliki z repozytoriów autorów oraz wcześniejszy eksport kompendiów. Połączenie nie pozwoliło ponownie pobrać wszystkich gotowych archiwów ZIP. Słowniki Kingmaker Tools pochodzą z lokalnej instalacji 6.4.1. Wersje i sumy kontrolne wynikowych plików EN znajdują się w [sources.json](sources.json).

W Alchemist Remaster Duct Tape 14.3.2 sprawdzono 19 dokumentów bez zmian tekstowych. W Companion Compendia 7.8.1 uwzględniono [Zwinną Postać (CC)](pl/compendium/pf2e-animal-companions.AC-Evolution-Feats.json) na podstawie polskiego przekładu atutu systemowego. W Workbench zachowano oryginalne techniczne nazwy makr wewnętrznych. Tłumaczenia kompendiów nie zawierają kodu makr.

W [tabeli Workbench](pl/compendium/xdy-pf2e-workbench.xdy-internal-tables.json) przetłumaczono wszystkie 1202 wyniki. Klucze i wartości EN porównano z [wersją autora](https://github.com/xdy/xdy-pf2e-workbench/blob/v7.7.6/src/packs/leveldb/xdy-internal-tables/Workbench_Adjectives_6XCLpWNE75sFYwF2.json) i lokalną bazą po migracji do Foundry 14. Nazwa `Workbench Adjectives` służy do wyszukiwania tabeli. Przymiotniki mają domyślną formę męską. Moduł nie odmienia wyniku według rodzaju rzeczownika. Eksporter przenosi starsze pole `text` do `description`, o ile wynik nie ma już opisu.

W teście z Babele sprawdzono 1704 dokumenty z 21 kompendiów KCTG, Kingmaker Tools, Workbench, Alchemist Remaster Duct Tape i RPG Numbers. Wykorzystano lokalne bazy i źródłowe dokumenty JSON z wersji podanych w tabeli. Resztę kompendiów sprawdzono przez porównanie plików EN/PL.

Dla modułów z własną polską wersją wykorzystano i uzupełniono przekłady udostępnione przez autorów w wydaniach wskazanych w tabelach. Dotyczy to m.in. Kingmaker Tools, Workbench, Bestiary Tracking, RPG Numbers, Item Activations, Ranged Combat, Reaction Checker i Summons Assistant. Zachowano identyfikatory, nazwy techniczne i przykłady rozpoznawane przez parser Subsystem Helper. Słowniki obejmują teksty udostępnione przez moduły do lokalizacji. Teksty wpisane wprost w kod zewnętrznych dodatków pozostają poza tym mechanizmem.

[Informacje licencyjne autorów](licenses) pochodzą z repozytoriów modułów dostarczających słowniki. Wspólne [zestawienie MIT](licenses/MIT.txt) obejmuje także źródło przymiotników Workbench. Przed publikacją warto wyjaśnić z autorem zakres [licencji Phil’s PF2e Action Colours](licenses/phils-pf2e-action-colours.txt) dla tłumaczeń ustawień. Autor osobno opisuje kod i teksty objęte warunkiem ND.

W trzech komunikatach domknięto znaczniki HTML w PL (Alchemist Remaster Duct Tape, Trigger Trove, Trigger Animation Trove). W Kingmaker Tools opis krytycznej porażki Gambitu Ofensywnego urywa się w EN. Wielokropek w polskim opisie wskazuje brak końcówki w źródle.

### Wcześniejsza korekta kompendiów

W trakcie migracji do PF2e 8.7.2 uzupełniono 524 brakujące opisy. Przy tłumaczeniu wykorzystano glosariusz, powtarzające się fragmenty wcześniejszego przekładu i lokalny model [OPUS-MT EN–PL z projektu Tatoeba Translation Challenge](https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/eng-pol) zespołu Helsinki-NLP (opus-2021-02-19, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Wagi modelu nie wchodzą w skład modułu. Ówczesna korekta objęła 78 kompendiów i 7 plików interfejsu.

[Uwagi do przekładu](../README.md#inne-różnice-w-źródłach) opisują poprawiony odsyłacz mangusty i dwa nowe opisy przedmiotów KCTG. Wspólne narzędzie `tools/localize.py` uwzględnia poprawkę odsyłacza podczas kontroli i przenoszenia tłumaczeń. Angielski plik źródłowy zachowuje oryginalny identyfikator.

W dodatkach skorygowano omyłki w opisach *Unicorn*, *Sharpshooter* i *Effect: Iridescent Salamander Support Benefit*. W 15 opisach wyposażenia skrócono część techniczną, zachowując reguły gry. Dotyczy to wpisów *Blunderbuss*, *Boarding Pike*, *Boarding Poleaxe*, *Buccaneer Musket*, *Carronade*, *Dragon Pistol*, *Grappling Hook*, *Grenado*, *Halberd*, *Hand Mortar*, *Powder Keg*, *Sawback Cutlass*, *Sea Service Pistol*, *Throwing Knives* i *Ratter's Poison*. Pliki źródłowe EN pozostały bez zmian.

## Aktualizacja

Uruchamiaj polecenia w `lang-pl-addons-pf2e`. Eksporter korzysta z Pythona 3.10+ i sąsiedniego [lang-pl-pf2e/pf2e.py](https://github.com/Lioheart/lang-pl-pf2e/blob/main/pf2e.py). Odczyt LevelDB wymaga [plyvel](https://pypi.org/project/plyvel/). Skrypt nie uruchamia makr ani skryptów pobranych modułów.

```bash
python3 pf2e_addons.py --audit
python3 pf2e_addons.py --save-release .cache/archiwa
python3 pf2e_addons.py --archives .cache/archiwa --target .cache/kontrola
```

Audyt odczytuje publiczne manifesty z sekcji `active` i `inactive` w [modules.json](modules.json). Zgłasza błędy pobierania, utratę zgodności oraz powrót wyłączonego źródła kodem 1. Zwykła synchronizacja dotyczy tylko `active`. Domyślnie skrypt wybiera ostatnie stabilne PF2e z zasobami JSON i wersję Foundry wskazaną w jego manifeście. Aby wskazać konkretne wydanie, użyj `--tag pf2e-8.7.2`.

Skrypt pobiera archiwum z pola `download`, sprawdza jego manifest i wersję, odczytuje słowniki EN, kompendia PF2e i foldery. Obsługuje LevelDB, NeDB, tablice JSON i dokumenty `_source` przy brakującym manifeście bazy. Łączy strony dzienników, wyniki tabel i przedmioty aktorów. Przy wielu systemach pomija kompendia i słowniki przypisane wyłącznie do innych systemów.

- Bez `--target` wynik trafia do `translation_addons/en/compendium`, `lang/en/modules` i `translation_addons/sources.json`. Przy innym katalogu docelowym oba zestawy trafiają do jego `en/compendium` i `en/modules`.
- Skrypt sprawdza wszystkie źródła i lokalne zmiany przed zapisem. Usuwa tylko nieaktualne pliki EN z poprzedniego indeksu o zachowanych sumach kontrolnych. Nie nadpisuje tłumaczeń PL. Dla nowego interfejsu dodaj słownik PL i wpis `languages` z polami `system` oraz `module` w manifeście.
- `--save-release` zachowuje archiwa i plik `versions.json` z wersjami oraz sumami SHA-256. `--archives` odtwarza eksport lokalnie. Przy własnych plikach `<id>.zip` bez indeksu dodaj `--pf2e-version 8.7.2 --foundry-version 14.371`.

### Kontrola tłumaczeń

```bash
mkdir -p .cache
python3 -m unittest discover -s tests
python3 ../lang-pl-pf2e/tools/localize.py check --source lang/en --target lang/pl
python3 ../lang-pl-pf2e/tools/localize.py check --source translation_addons/en --target translation_addons/pl --report .cache/dodatki.tsv
FOUNDRY_APP=/ścieżka/do/Foundry/resources/app node tests/translations.mjs
```

[Test słowników](../tests/test_translations.py) sprawdza również warianty `plural` i `select` w Kingmaker Tools. Do sprawdzania i przenoszenia przekładów użyj wersji `tools/localize.py` z obsługą ICU. Starsza wersja myliła pojedyncze słowa w wariantach z nazwami parametrów.

Aby przenieść wcześniejsze tłumaczenia do osobnego, nowego katalogu roboczego z zachowaniem ręcznych korekt, można użyć następujących poleceń.

```bash
python3 pf2e_addons.py --target .cache/dodatki
python3 ../lang-pl-pf2e/tools/localize.py migrate --source .cache/dodatki/en --target .cache/dodatki/pl --old translation_addons --old lang --old ../lang-pl-pf2e/lang
python3 ../lang-pl-pf2e/tools/localize.py check --source .cache/dodatki/en --target .cache/dodatki/pl --report .cache/dodatki/przeglad.tsv
```

W raporcie sprawdź teksty pozostawione po angielsku. Po korekcie przenieś osobno pliki kompendiów i interfejsów oraz zaktualizuj indeks EN. Zachowaj też trzy słowniki PL bez pary EN.

Kod współdzielony z polskim tłumaczeniem systemu jest objęty [licencją MIT](../licenses/lang-pl-pf2e-MIT.txt).
