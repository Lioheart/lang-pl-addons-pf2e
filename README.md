# PF2e Dodatkowe Polskie Tłumaczenie

![All Downloads](https://img.shields.io/github/downloads/Lioheart/lang-pl-addons-pf2e/total)
![Latest Version Downloads](https://img.shields.io/github/downloads/Lioheart/lang-pl-addons-pf2e/latest/total)
![Forge Installs](https://img.shields.io/badge/dynamic/json?label=Forge%20Installs&query=package.installs&suffix=%25&url=https%3A%2F%2Fforge-vtt.com%2Fapi%2Fbazaar%2Fpackage%2Flang-pl-addons-pf2e)

<a href="https://www.buymeacoffee.com/lioheart77" target="_blank"><img src="https://cdn.buymeacoffee.com/buttons/v2/default-blue.png" alt="Wesprzyj mnie" style="height: 60px !important;width: 217px !important;" ></a>

Moduł tłumaczy interfejsy i kompendia dodatków do Pathfindera 2e. Zawiera też opcje rozszerzające działanie systemu.

[Lista 46 modułów, wersje i zgodność z Foundry 14.371 oraz PF2e 8.7.2](translation_addons/README.md)

## Dodatkowe opcje

### Opisy run na przedmiotach

Wyświetla opisy run na broni oraz pancerzu.

![obraz](https://github.com/user-attachments/assets/45058316-8b7a-4b93-810e-154889a0f6cf)

### Tłumaczenie modułów

Tłumaczenie kompendiów można wyłączyć w ustawieniach modułu. Pozostałe funkcje działają niezależnie.

### Efekt "Przed turą"

Dodaje efekt "przed turą" na samym początku walki, aby w prosty sposób rozpoznać, który z walczących może wykorzystać swoją reakcję.

### Ikony ustawień

Pokazuje, czy dane ustawienie jest globalne, czy dotyczy tylko klienta.

### Niestandardowy styl dzienników

Zmienia sposób wyświetlania dzienników.

### Nieśmiercionośne i śmiercionośne obrażenia

Dodaje przycisk na karcie postaci, umożliwiający użycie nieśmiercionośnych lub śmiercionośnych obrażeń każdej broni.

<img width="507" height="102" alt="obraz" src="https://github.com/user-attachments/assets/3bfb1b20-f876-4d0c-84a5-b779a44c25fd" />

### Automatyzacja czasu gry

Możliwość włączenia u góry ekranu HUD z czasem gry, który automatyzuje się według ustawień.

![Zrzut ekranu 2025-07-05 191208](https://github.com/user-attachments/assets/c8704dd3-dfad-485d-96b5-76ea9e0930d7)

### Możliwość sprzedaży przedmiotów u kupca (dla MG)

Możliwość sprzedawania przedmiotów u kupca.

### Efekt "Wykorzystano reakcję"

Umożliwia włączenie automatycznego efektu dla aktorów, którzy wykorzystali swoją reakcję.

### Znaczniki rund na czacie

Pozwala oddzielić rundy za pomocą informacji na czacie.

<img width="297" height="51" alt="obraz" src="https://github.com/user-attachments/assets/48f3d6f8-56a1-4e99-8a69-393b858b72c3" />

### Efekty eksploracji

Włącza automatyczne efekty eksploracji na aktorze.

### Przygotowano akcję

Dodaje efekt "Przygotowano akcję" dla aktora, który użył tej zdolności.

### Własny znacznik tury

Zmienia domyślny znacznik tury na własny okrąg.

<img width="396" height="386" alt="obraz" src="https://github.com/user-attachments/assets/0efbb1a4-bb69-46c4-9e56-37743557d71f" />

### Zmiana głównej czcionki

Możliwość zmiany głównej czcionki przez każdego gracza z osobna.

<img width="805" height="103" alt="obraz" src="https://github.com/user-attachments/assets/c028e1bc-0fa8-4839-996d-f0adbeb13aad" />

### Kolumna obrażeń bazowych

Dodaje szybki podgląd na średnie obrażenia danej broni. Wliczone są tylko runy uderzeń.

<img width="493" height="84" alt="obraz" src="https://github.com/user-attachments/assets/6d5fd26f-e854-4ff7-8c56-db081f28d162" />

## Tłumaczenia

[Lista plików i postęp korekty](POSTEP.md)

Babele wczytuje **79 kompendiów z 24 modułów** (3452 dokumenty) i 18 plików z nazwami folderów z [katalogu PL](translation_addons/pl/compendium). Odpowiedniki EN służą do kontroli zmian i przełączania języka. Moduł może działać bez zainstalowanego [tłumaczenia systemu](https://github.com/Lioheart/lang-pl-pf2e).

Foundry wczytuje [polskie słowniki](lang/pl/modules) po włączeniu odpowiednich dodatków w PF2e. Jest ich **31**, w tym 28 z bieżącym odpowiednikiem EN. Gdy moduł zawiera już plik PL, Foundry wczytuje nasze poprawki po nim. Ustawienie tłumaczeń Babele dotyczy tylko kompendiów. [Wykaz źródeł](translation_addons/README.md) podaje zakres przekładu każdego dodatku i opisuje aktualizację.

### Czas trwania efektów w PF2e Automations

W [polskim kompendium efektów](translation_addons/pl/compendium/pf2e-automations.effects.json) nazwy i opisy obu kart podają czas zapisany w polu `system.duration` modułu. Zmiany dotyczą wyłącznie tekstu wyświetlanego po polsku. Klucze Babele, [plik EN](translation_addons/en/compendium/pf2e-automations.effects.json) i działanie kart pozostają bez zmian.

| Oryginalny klucz | Rozbieżność w EN | Nazwa i czas trwania w PL |
| --- | --- | --- |
| `Effect: Fleeing for 1 minute` | Nazwa mówi o 1 minucie. Opis i ustawienia efektu wskazują 1 rundę. | **Efekt: Ucieczka przez 1 rundę** |
| `Effect: Paralyzed for 4 round` | Opis mówi o 1 rundzie. Nazwa i ustawienia efektu wskazują 4 rundy. | **Efekt: Sparaliżowany na 4 rundy** |

### Inne różnice w źródłach

- **Animal Companions** — w wersji 7.8 angielski [efekt wsparcia mangusty](translation_addons/en/compendium/pf2e-animal-companions.AC-effects.json) odsyła do kreta (`vvuB2kEzRYSs4IpH`). W [polskim efekcie](translation_addons/pl/compendium/pf2e-animal-companions.AC-effects.json) odsyłacz prowadzi do [karty wsparcia mangusty](translation_addons/pl/compendium/pf2e-animal-companions.AC-Support.json) (`D8uiA6qJN2NfxDjx`). Karta prowadzi z powrotem do efektu (`PL26HLGEitQSAsWV`). Poprawiono też wzmiankę o ważce w opisie jednorożca i wzmiankę o zwiadowcy przy awansie strzelca wyborowego.
- **KCTG** — w EN Naramienniki Zielonego Druida powtarzają opis kaptura, a Pas Dziedzictwa Księżyca opis peleryny. W [polskim kompendium](translation_addons/pl/compendium/kctg-2e.kctg-2e-armaments.json) oba przedmioty mają osobne opisy oparte na ilustracjach z modułu. Uwagi dla MG i statystyki pozostały bez zmian.
- **Kingmaker Tools** — w dzienniku przy krytycznej porażce podczas przygotowywania podstawowego posiłku brakuje nazwy stanu. Uzupełniono ją na podstawie karty efektu, która nakłada Mdłości 1.
- **Specific Familiars** — w dwóch pierwszych naparach tapira i odpowiadających im efektach tekst `disease of poison` odczytano zgodnie z warunkami działania premii. Premia do rzutu obronnego dotyczy zarówno choroby, jak i trucizny.
- **Thaumaturge Effects** — przy Korzyści Adepta dla Kielicha zachowano wzór dodatku na tymczasowe PW po łyku (`2 + modyfikator Charyzmy + poziom`). Różni się on od wersji systemowej.
- **Workbench** — wprowadzenie do modyfikatora cienia w EN opisuje przemianę w mumię. W PL opisuje przemianę w cień zgodnie z dalszą częścią karty. [Tabela przymiotników](translation_addons/pl/compendium/xdy-pf2e-workbench.xdy-internal-tables.json) zawiera 1202 polskie wyniki. Zachowano nazwę `Workbench Adjectives`, po której moduł wyszukuje tabelę.

### Terminologia i kontrola plików

Nazwy porównano z [glosariuszem PF2e](https://github.com/Lioheart/lang-pl-pf2e/blob/main/GLOSARIUSZ.md) i polskimi kompendiami systemu. Przy zbieżności nazw rozstrzyga znaczenie wpisu. W KCTG `Sled` oznacza różne rodzaje sań. `Sudden Shift` to Nagła Zmiana postaci eidolona roju, a `Skeletal Giant` w Summons Assistant to Szkieletowy Olbrzym z zaklęcia przywołującego.

W repozytorium brakuje angielskich odpowiedników słowników Harrow Deck, Kingmaker i Tokens Characters. Sprawdzono ich polskie teksty, klucze i zgodność z terminologią systemu. W oryginale zachowano treść licencji OGL i GNU AGPL w Kingmaker Tools, identyfikatory tłumaczeń oraz nazwy techniczne używane przez makra, m.in. w Workbench.

[Test zgodności z EN](tests/test_translations.py) sprawdza strukturę plików, znaczniki, polecenia Foundry, identyfikatory UUID, warianty ICU oraz przykłady JSON. Etykiety interfejsu w nawiasach kwadratowych w Summons Assistant i RPG Numbers można tłumaczyć. W rzutach tłumaczony jest tylko podpis po `#`, np. `[[/r 1d4 #rounds]]` → `[[/r 1d4 #rundy]]`.

Jedyny wyjątek dla UUID dotyczy pola `description` wpisu `Effect: Mongoose Support Benefit` w `pf2e-animal-companions.AC-effects.json`. Test wymaga odsyłacza do mangusty i sprawdza podpisy obu odsyłaczy między kartą a efektem. Na karcie kreta nadal obowiązuje identyfikator kreta. Porównanie odbywa się w pamięci, bez zapisu do plików EN.

Aby sprawdzić tłumaczenia i czas trwania efektów Automations, uruchom w katalogu modułu `python3 -m unittest discover -s tests -p test_translations.py`.

# Additional PF2e Features
You can disable the translation to use the features included in this module.

## Additional Features

### Rune Descriptions on Items

Displays rune descriptions on weapons and armor.

![obraz](https://github.com/user-attachments/assets/8027002e-e5dc-41ef-a28f-26ccec2f490c)

### Module Translations

Allows you to enable translations for modules from the list below. Translations can be disabled if you only want to use the extra features.

### "Before Turn" Effect

Adds a "Before Turn" effect at the very beginning of combat to easily recognize which combatants can use their reaction.

### Settings Icons

Indicates whether a setting is global or client-specific.

### Custom Journal Style

Changes the visual style of journals.

### Nonlethal and Lethal Damage

Adds a button to the character sheet allowing any weapon to be used for nonlethal or lethal damage.

<img width="507" height="102" alt="obraz" src="https://github.com/user-attachments/assets/3bfb1b20-f876-4d0c-84a5-b779a44c25fd" />

### In-Game Time Automation

Allows enabling a game time HUD at the top of the screen that automatically updates based on settings.

![obraz](https://github.com/user-attachments/assets/109955cf-8bf5-47bb-9cb7-01a25a2f240e)

### Possibility to sell items to a merchant (for GM)

The ability to sell items to a merchant.

### “Reaction Used” Effect

Enables an automatic effect for actors who have used their reaction.

### Round Markers in Chat

Allows separating rounds with informational messages in the chat.

<img width="300" height="54" alt="obraz" src="https://github.com/user-attachments/assets/e315da3a-3eab-4471-be9e-5f0ab0803d78" />

### Exploration Effects

Enables automatic exploration effects on the actor.

### “Ready Action”

Adds a “Ready Action” effect to an actor who used this ability.

### Custom Turn Marker

Replaces the default turn marker with a custom circular one.

<img width="396" height="386" alt="image" src="https://github.com/user-attachments/assets/0efbb1a4-bb69-46c4-9e56-37743557d71f" />

### Main Font Change

Allows each player to change the main font individually.

<img width="805" height="120" alt="obraz" src="https://github.com/user-attachments/assets/6d8704c6-ad07-40c7-931d-a9e369d4eec5" />

### Base Damage Column

Adds a quick preview of the average damage for a given weapon. Only striking runes are included.

<img width="490" height="79" alt="obraz" src="https://github.com/user-attachments/assets/467d53b8-d247-408b-bc75-29d38cae4640" />
