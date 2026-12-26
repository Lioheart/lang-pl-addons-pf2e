import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { resolve } from "node:path";
import { test } from "node:test";
import { pathToFileURL } from "node:url";

const read = path => readFile(new URL("../" + path, import.meta.url));
const manifest = JSON.parse(await read("module.json"));

test("Babele rejestruje kompendia dodatków niezależnie od tłumaczenia systemu", async () => {
    let init;
    let enabled = true;
    globalThis.Hooks = {
        once(name, fn) { if (name === "babele.init") init = fn; },
        on() {}
    };
    globalThis.game = {
        settings: {
            settings: new Map(),
            register(id, key, options) { this.settings.set(`${id}.${key}`, options); },
            get: () => enabled
        },
        modules: new Map(), system: { id: "pf2e" }, i18n: { localize: key => key }
    };
    await import("../scripts/module.js");
    const dirs = [];
    const converters = [];
    const babele = {
        register: setup => dirs.push(setup),
        registerConverters: mapping => converters.push(mapping)
    };
    init(babele);
    assert.deepEqual(dirs, [{ module: manifest.id, lang: "pl", dir: "translation_addons/pl/compendium" }]);
    assert.equal(converters.length, 1);
    const rules = [{ key: "Test", label: "Original", value: 1 }];
    const changes = { 0: { label: "Przekład", value: 10 } };
    assert.deepEqual(converters[0].pf2eText(rules, changes, null, null, null, null, { path: "system.rules" }),
        [{ key: "Test", label: "Przekład", value: 1 }]);

    game.modules.set("lang-pl-pf2e", { active: true });
    init(babele);
    assert.equal(converters.length, 1);
    assert.equal(dirs.length, 2);
    enabled = false;
    init(babele);
    enabled = true;
    game.system.id = "sf2e";
    init(babele);
    assert.equal(dirs.length, 2);
});

test("Foundry ładuje dodatkowe słowniki wyłącznie dla aktywnych modułów", {
    skip: !process.env.FOUNDRY_APP
}, async () => {
    const app = path => pathToFileURL(resolve(process.env.FOUNDRY_APP, path)).href;
    await import(app("common/primitives/set.mjs"));
    const { default: Localization } = await import(app("client/helpers/localization.mjs"));
    const { orderAddonTranslations } = await import("../scripts/module.js");
    globalThis.foundry = { utils: await import(app("common/utils/helpers.mjs")) };
    globalThis.CONFIG = { supportedLanguages: { pl: "Polski", en: "English" }, debug: {} };
    globalThis.CONST = { CORE_SUPPORTED_LANGUAGES: [], vtt: "Foundry" };
    globalThis.document = { documentElement: { setAttribute() {} } };
    globalThis.Hooks = { callAll() {} };
    const all = manifest.languages.filter(item => item.module).map(item => item.module);
    assert.ok(all.length);
    for (const active of [[], ...all.map(id => [id]), all]) {
        const fetched = [];
        const modules = new Map([[manifest.id, { ...manifest, active: true, languages: new Set(manifest.languages) }]]);
        for (const id of all) modules.set(id, { id, active: active.includes(id), languages: new Set() });
        globalThis.game = { system: { id: "pf2e", languages: [] }, modules };
        orderAddonTranslations();
        game.i18n = new Localization("pl");
        globalThis.fetch = async path => {
            fetched.push(path);
            return new Response(await read(path));
        };
        await game.i18n.setLanguage("pl");
        assert.deepEqual(fetched, ["lang/pl.json", ...active.map(id => `lang/pl/modules/${id}.json`), "lang/en.json"]);
    }

    // Nawet jeśli wbudowany słownik jest później w kolejce, musi zachować
    // dodatkowe klucze i nie może nadpisać poprawionych polskich tekstów.
    const id = "pf2e-animist";
    const native = { lang: "pl", path: "native-pl.json" };
    const localPath = `lang/pl/modules/${id}.json`;
    const local = JSON.parse(await read(localPath))[id];
    const key = Object.keys(local)[0];
    for (const first of [true, false]) {
        const data = [
            [manifest.id, { ...manifest, active: true, languages: new Set(manifest.languages) }],
            [id, { id, active: true, languages: new Set([native]) }]
        ];
        game.modules = new Map(first ? data : data.reverse());
        const paths = [];
        globalThis.fetch = async path => {
            paths.push(path);
            return new Response(path === native.path
                ? JSON.stringify({ [id]: { [key]: "Stara wersja", extra: "Dodatkowy tekst" } })
                : await read(path));
        };
        orderAddonTranslations();
        await game.i18n.setLanguage("pl");
        assert.deepEqual(paths.filter(path => [native.path, localPath].includes(path)), [native.path, localPath]);
        assert.equal(game.i18n.translations[id][key], local[key]);
        assert.equal(game.i18n.translations[id].extra, "Dodatkowy tekst");
    }
});
