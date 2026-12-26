# Kompendia dodatków PF2e

Dnia 16 grudnia 2026 r. sprawdzono 27 modułów z [dotychczasowego repozytorium](https://github.com/Lioheart/lang-pl-addons-pf2e/tree/3757104daf8f35a68ec0bc553b6e32ce66c8db3f/translation_addons) i porównano ich wykaz z [Transifex](https://app.transifex.com/foundry_pl/pf2e-pl/content/). Zachowano 20 modułów, wyłączono 7, dodano 3. Z 23 archiwów odczytano **78 kompendiów i 3445 dokumentów** dla [PF2e 8.7.2](https://github.com/foundryvtt/pf2e/releases/tag/pf2e-8.7.2) i Foundry 14.371.

W tabelach podano wersje w chwili eksportu. Nazwa modułu prowadzi do jego strony w katalogu Foundry. Adresy sprawdzanych manifestów są w [modules.json](modules.json), a wersje i sumy kontrolne plików EN w [sources.json](sources.json).

## Warunki włączenia

- Pole `compatibility.verified` wskazuje co najmniej generację 14. Uwzględniamy także ograniczenia `minimum` i `maximum` dla Foundry i PF2e. Zgodnie z [dokumentacją manifestów](https://foundryvtt.com/article/module-development/) numer w `verified` informuje o wersji sprawdzonej przez autora. Starszy numer w tym polu sam w sobie nie wyklucza działania w nowszej wersji.
- Moduł deklaruje PF2e w `relationships.systems` lub bezpośrednio w kompendium. W pakietach wielosystemowych pomijamy paczki oznaczone jako przeznaczone dla innego systemu.
- Weryfikujemy także manifest dołączony do archiwum, odczyt bazy i liczbę wyeksportowanych dokumentów. Nie uruchamiamy kodu ani makr dodatku. Test obejmuje dane do tłumaczenia. Działanie modułu z jego zależnościami w świecie gry wymaga osobnego sprawdzenia.

## Zachowane moduły

| Moduł | Wersja | Foundry verified | Paczki PF2e |
|---|---:|---:|---:|
| [Kris's Compendium of Trade Goods](https://foundryvtt.com/packages/kctg-2e) | 1.34.0 | 14.363 | 2 |
| [Alchemist Remaster Duct Tape](https://foundryvtt.com/packages/pf2e-alchemist-remaster-ducttape) | 14.3.1 | 14 | 3 |
| [Companion Compendia](https://foundryvtt.com/packages/pf2e-animal-companions) | 7.8 | 14 | 11 |
| [Animist](https://foundryvtt.com/packages/pf2e-animist) | 0.3.1 | 14.360 | 1 |
| [Automations](https://foundryvtt.com/packages/pf2e-automations) | 1.4.13 | 14.360 | 3 |
| [Utility Buttons](https://foundryvtt.com/packages/pf2e-flatcheck-helper) | 0.22.0 | 14 | 1 |
| [Initiative Effect](https://foundryvtt.com/packages/pf2e-initiative-effect) | 0.4.0 | 14.360 | 1 |
| [Item Activations](https://foundryvtt.com/packages/pf2e-item-activations) | 14.3.3 | 14 | 2 |
| [Animation Macros](https://foundryvtt.com/packages/pf2e-jb2a-macros) | 2.20.3 | 14 | 3 |
| [Kineticist's Companion](https://foundryvtt.com/packages/pf2e-kineticists-companion) | 2.1.3 | 14 | 2 |
| [Kingmaker Tools](https://foundryvtt.com/packages/pf2e-kingmaker-tools) | 6.4.1 | 14 | 8 |
| [Macros](https://foundryvtt.com/packages/pf2e-macros) | 1.1.12 | 14.370 | 2 |
| [Ranged Combat](https://foundryvtt.com/packages/pf2e-ranged-combat) | 8.0.9 | 14 | 3 |
| [Reaction Checker](https://foundryvtt.com/packages/pf2e-reaction) | 1.4.4 | 14.360 | 1 |
| [Relics](https://foundryvtt.com/packages/pf2e-relics) | 1.5.1 | 14 | 5 |
| [Specific Familiars](https://foundryvtt.com/packages/pf2e-specific-familiars) | 14.4.1 | 14 | 6 |
| [Summons Assistant](https://foundryvtt.com/packages/pf2e-summons-assistant) | 2.22.1 | 14 | 3 |
| [Summons Helper](https://foundryvtt.com/packages/pf2e-summons-helper) | 1.1.1 | 14.360 | 3 |
| [Exploit Vulnerability](https://foundryvtt.com/packages/pf2e-thaum-vuln) | 2.1.2 | 14.363 | 2 |
| [Trigger Trove](https://foundryvtt.com/packages/pf2e-trigger-trove) | 2.6.1 | 14 | 2 |

W przypadku Animist, Macros i Summons Helper stare odsyłacze do Dropbox prowadziły do wydań dla Foundry 12 lub 13. Skrypt pobiera obecny adres manifestu z pola „Manifest URL” w katalogu Foundry. W Summons Assistant działa już odczyt zagnieżdżonych przedmiotów aktorów. W Kingmaker Tools uwzględniono również obie paczki tabel losowych.

## Nowe moduły

| Moduł | Wersja | Foundry verified | Paczki PF2e |
|---|---:|---:|---:|
| [Bestiary Tracking](https://foundryvtt.com/packages/pf2e-bestiary-tracking) | 1.3.10 | 14.368 | 1 |
| [Playtest Data](https://foundryvtt.com/packages/pf2e-playtest-data) | 7.1 | 14.361 | 6 |
| [Workbench](https://foundryvtt.com/packages/xdy-pf2e-workbench) | 7.7.6 | 14.365 | 7 |

W Workbench zachowano oryginalne techniczne nazwy makr wewnętrznych. Tłumaczenie nie zawiera kodu wykonawczego makr.

## Moduły usunięte z aktywnego zestawu

| Moduł | Wersja | Powód |
|---|---:|---|
| [Elemental Ammunition](https://foundryvtt.com/packages/elemental-ammunition-for-pf2e) | v12.0.6 | Ostatnia weryfikacja dla Foundry 12 |
| [Hopefinder](https://foundryvtt.com/packages/hopefinder) | 1.1 | Ostatnia weryfikacja dla Foundry 13 |
| [Action Support](https://foundryvtt.com/packages/pf2e-action-support) | 0.4.1 | Manifest zwraca Foundry 12.328 |
| [Assistant](https://foundryvtt.com/packages/pf2e-assistant) | 8.1.2 | Zgodny z v14, ale nie zawiera już kompendiów |
| [Exploration Effects](https://foundryvtt.com/packages/pf2e-exploration-effects) | release-3.0.2 | Ostatnia weryfikacja dla Foundry 11 |
| [Variant Cantrips](https://foundryvtt.com/packages/pf2e-variant-cantrips) | 1.0.1 | Ostatnia weryfikacja dla Foundry 12 |
| [Prisha's Precious Projectiles](https://foundryvtt.com/packages/prishas-precious-projectiles) | 2.0.0 | Ostatnia weryfikacja dla Foundry 13.347 |

Dodatkowo sprawdzono kandydaturę [RPG Numbers 14.1.8](https://github.com/ChasarooniZ/pf2e-rpg-numbers/releases/tag/14.1.8). Mimo deklaracji zgodności brakuje pliku `MANIFEST-000192`, na który wskazuje `CURRENT` bazy LevelDB z makrami. Ten dodatek pominięto.

## Zakres przekładu

[Lista plików i stan redakcji](../POSTEP.md) obejmują słowniki interfejsu i kompendia. Słowniki Animist, Award XP oraz Wayfinder mają pary EN/PL. Dla Harrow, Kingmaker i Tokens Characters zachowano wcześniejsze polskie słowniki bez aktualnych plików EN.

W trakcie migracji do PF2e 8.7.2 uzupełniono 524 brakujące opisy. Przy tłumaczeniu wykorzystano glosariusz, powtarzające się fragmenty wcześniejszego przekładu i lokalny model [OPUS-MT EN–PL z projektu Tatoeba Translation Challenge](https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/eng-pol) zespołu Helsinki-NLP (opus-2021-02-19, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Wagi modelu nie wchodzą w skład modułu. Sprawdzono wszystkie 78 kompendiów i 7 plików interfejsu.

[Uwagi do przekładu](../README.md#inne-różnice-w-źródłach) opisują poprawiony odsyłacz mangusty i dwa nowe opisy przedmiotów KCTG. Wspólne narzędzie `tools/localize.py` uwzględnia poprawkę odsyłacza podczas kontroli i przenoszenia tłumaczeń. Angielski plik źródłowy zachowuje oryginalny identyfikator.

W dodatkach skorygowano omyłki w opisach *Unicorn*, *Sharpshooter* i *Effect: Iridescent Salamander Support Benefit*. W 15 opisach wyposażenia skrócono część techniczną, zachowując reguły gry. Dotyczy to wpisów *Blunderbuss*, *Boarding Pike*, *Boarding Poleaxe*, *Buccaneer Musket*, *Carronade*, *Dragon Pistol*, *Grappling Hook*, *Grenado*, *Halberd*, *Hand Mortar*, *Powder Keg*, *Sawback Cutlass*, *Sea Service Pistol*, *Throwing Knives* i *Ratter's Poison*. Pliki źródłowe EN pozostały bez zmian.

## Aktualizacja

Polecenia wykonuj w głównym katalogu repozytorium `lang-pl-addons-pf2e`. Do aktualizacji potrzebujesz Pythona 3.10 lub nowszego i sąsiedniego repozytorium [lang-pl-pf2e](https://github.com/Lioheart/lang-pl-pf2e) z narzędziami `pf2e.py` i `tools/localize.py`. Eksport baz LevelDB wymaga biblioteki [plyvel](https://pypi.org/project/plyvel/). Sam audyt odczytuje tylko publiczne manifesty.

```bash
python3 pf2e_addons.py --audit
python3 pf2e_addons.py
python3 ../lang-pl-pf2e/tools/localize.py check --source translation_addons/en --target translation_addons/pl --report /tmp/dodatki.tsv
python3 ../lang-pl-pf2e/tools/localize.py check --source lang/en --target lang/pl
python3 -m unittest discover -s tests
FOUNDRY_APP=/ścieżka/do/Foundry/resources/app node tests/translations.mjs
```

Audyt zgłasza utratę zgodności albo powrót wyłączonego modułu kodem wyjścia 1. W [modules.json](modules.json) przenieś wtedy właściwy wpis między `active` i `inactive` po weryfikacji wydania. Nowe pozycje w `active` mają postać pary identyfikatora modułu i adresu manifestu HTTPS. Skrypt korzysta z pola `download` i odczytuje wyłącznie zawartość kompendiów.

Eksport zapisuje angielskie dane w `translation_addons/en/compendium`. Po udanej konwersji wszystkich modułów usuwa wyłącznie nieaktualne pliki EN z poprzedniego indeksu, jeśli ich sumy kontrolne się zgadzają. Zmiany lokalne w tych plikach zatrzymują synchronizację. Katalog PL pozostaje bez zmian.

Aby przygotować następne wydanie z zachowaniem ręcznych korekt, można najpierw wygenerować dane w osobnym katalogu. Ścieżki podane w `--old` powinny zawierać parę folderów `en/compendium` i `pl/compendium`. Pierwszy katalog ma pierwszeństwo.

```bash
python3 pf2e_addons.py --target .cache/dodatki
python3 ../lang-pl-pf2e/tools/localize.py migrate --source .cache/dodatki/en --target .cache/dodatki/pl --old translation_addons --old ../lang-pl-pf2e/lang
python3 ../lang-pl-pf2e/tools/localize.py check --source .cache/dodatki/en --target .cache/dodatki/pl --report .cache/dodatki/przeglad.tsv
```

Katalog docelowy migracji PL musi być nowy. Po sprawdzeniu zmian przenieś razem `en`, `pl` i `sources.json`. Raport TSV zawiera pola o identycznym brzmieniu, w tym nazwy własne, klucze lokalizacji i jeszcze nieprzetłumaczone teksty. Stare przekłady z Transifex i GitHub wykorzystano wyłącznie po dopasowaniu źródła i sprawdzeniu parametrów. Przy rozbieżności pozostawiono bieżący tekst angielski do redakcji.

Bez połączenia z siecią użyj `python3 pf2e_addons.py --archives /ścieżka/do/archiwów --pf2e-version 8.7.2 --foundry-version 14.371`. Każde archiwum musi mieć nazwę `<id>.zip`. Zachowaj sumy kontrolne z `sources.json` do porównania wyników.

Kod współdzielony z polskim tłumaczeniem systemu jest objęty [licencją MIT](../licenses/lang-pl-pf2e-MIT.txt).
