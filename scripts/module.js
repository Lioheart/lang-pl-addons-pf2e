import { pf2eText } from "./pf2e-text.js";
import { registerSettings, registerAddonTranslationSetting } from "./settings.js";
import { toggleJournalStyle } from "./toggle-journal-style.js";
import { initializeJournalFont, addJournalFontResetButton } from "./journal-font.js";

const MOD_ID = "lang-pl-addons-pf2e";
const LANG = "pl";

// Foundry 14 scala słowniki w kolejności modułów. Jeżeli dodatek zawiera
// własny plik PL, wczytaj nasze poprawki tuż po nim, raz na sesję.
// Zbiory languages są obiektami klienta. Manifesty na dysku pozostają bez zmian.
export function orderAddonTranslations() {
    if (game.system.id !== "pf2e") return;
    const own = game.modules.get(MOD_ID).languages;
    for (const entry of own) {
        if (!entry.module || entry.lang !== LANG) continue;
        const addon = game.modules.get(entry.module);
        if (!addon?.active || !addon.languages.some(l => l.lang === LANG && (!l.system || l.system === "pf2e"))) continue;
        addon.languages.add(entry);
        own.delete(entry);
    }
}

Hooks.once("init", () => {
    orderAddonTranslations();
    registerSettings();
    initializeJournalFont();
    addJournalFontResetButton();
});

Hooks.once("ready", () => {
    const isEnabled = game.settings.get(MOD_ID, "enableJournalStyle");
    toggleJournalStyle(isEnabled);
});

Hooks.once("babele.init", (babele) => {
    if (game.system.id !== "pf2e") return;
    registerAddonTranslationSetting();

    const useAddonTranslations = game.settings.get(MOD_ID, "enableAddonTranslations");

    if (!useAddonTranslations) {
        console.log(`[${MOD_ID}] Tłumaczenia dodatków Babele wyłączone w ustawieniach`);
        return;
    }

    if (!game.modules.get("lang-pl-pf2e")?.active) {
        babele.registerConverters({ pf2eText });
    }
    babele.register({
        module: MOD_ID,
        lang: LANG,
        dir: "translation_addons/pl/compendium"
    });

    console.log(`[${MOD_ID}] Tłumaczenia dodatków Babele zarejestrowane`);
});
