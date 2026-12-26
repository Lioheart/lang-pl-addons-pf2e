"""Testy offline. Nie korzystają z instalacji Foundry ani katalogu użytkownika."""

import contextlib
import hashlib
import io
import json
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

import pf2e_addons as addons


def manifest():
    return {
        "id": "test-pack",
        "version": "1.2.0",
        "compatibility": {"minimum": "14.360", "maximum": 14, "verified": "14.361"},
        "relationships": {"systems": [
            {"id": "pf2e", "compatibility": {"minimum": "8.5", "verified": "8.5"}},
            {"id": "sf2e"},
        ]},
        "packs": [
            {"system": "pf2e", "name": "AC-Test", "path": "packs/test.db", "label": "Test", "type": "Item"},
            {"system": "sf2e", "name": "sf-test", "path": "packs/star", "label": "Star", "type": "Item"},
        ],
    }


class AddonTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)

    def zip_module(self, data, files):
        path = self.root / "test-pack.zip"
        with zipfile.ZipFile(path, "w") as archive:
            archive.writestr("build/module.json", json.dumps(data))
            for name, contents in files.items():
                archive.writestr("build/" + name, contents if isinstance(contents, bytes) else json.dumps(contents))
        return path

    def test_ui_only_module_and_language_filters(self):
        data = manifest()
        del data["relationships"], data["packs"]
        data["languages"] = [
            {"lang": "en", "path": "./lang/en.json"},
            {"lang": "en", "path": "pf2e.en.json", "system": "pf2e"},
            {"lang": "en", "path": "star.json", "system": "sf2e"},
            {"lang": "en", "path": "optional.json", "module": "unrelated"},
            {"lang": "de", "path": "de.json"},
        ]
        files = {"lang/en.json": {"ui": {"a": "A"}}, "pf2e.en.json": {"ui": {"b": "B"}, "ui.c": "C"}}
        archive = self.zip_module(data, files)
        _, packs, ui = addons.extract(archive, "test-pack", "14.371", "8.7.2", include_ui=True)
        self.assertEqual(packs, {})
        self.assertEqual(ui, {"ui": {"a": "A", "b": "B"}, "ui.c": "C"})
        files["pf2e.en.json"] = {"ui": {"a": "conflict"}}
        with self.assertRaisesRegex(ValueError, "Sprzeczne"):
            addons.extract(self.zip_module(data, files), "test-pack", "14.371", "8.7.2", include_ui=True)
        data["languages"][0]["path"] = "../wrong.json"
        with self.assertRaisesRegex(ValueError, "ścieżka słownika"):
            addons.language_paths(data)
        data["relationships"] = {"systems": [{"id": "sf2e"}]}
        with self.assertRaises(addons.Incompatible):
            addons.compatible_packs("test-pack", data, "14.371", "8.7.2")

    def test_json_packs_folders_and_embedded_items(self):
        data = manifest()
        data["packs"].insert(0, {"name": "actors", "type": "Actor", "label": "Actors", "path": "packs/actors"})
        data["packFolders"] = [{"name": "Root", "folders": [
            {"name": "Other", "packs": ["sf-test"]}, {"name": "Items", "packs": ["AC-Test"]}]}]
        item = {"_id": "A", "type": "feat", "name": "Item"}
        actor = {"name": "Actor", "items": [
            {**item, "_stats": {"compendiumSource": "Compendium.test-pack.AC-Test.Item.A"}}]}
        archive = self.zip_module(data, {"packs/test.json": [item], "packs/actors.json": [actor],
                                         "packs/test_folders.json": [{"_id": "F", "name": "Folder"}]})
        _, output = addons.extract(archive, "test-pack", "14.371", "8.7.2")
        self.assertEqual(output["test-pack._packs-folders.json"]["entries"], {"Root": "Root", "Items": "Items"})
        self.assertEqual(output["test-pack.AC-Test.json"]["folders"], {"Folder": "Folder"})
        self.assertNotIn("items", output["test-pack.actors.json"]["entries"]["Actor"])

    def test_source_for_missing_leveldb_manifest(self):
        data = manifest()
        data["packs"][0].update(type="Macro", path="packs/test")
        path = "packs/test/_source/macro.json"
        files = {"packs/test/CURRENT": b"MANIFEST-000192\n",
                 path: {"_id": "M", "_key": "!macros!M", "name": "Example", "command": "ignored"},
                 "packs/test/_source/folder.json": {"_id": "F", "_key": "!folders!F", "name": "Notes"}}
        _, output = addons.extract(self.zip_module(data, files), "test-pack", "14.371", "8.7.2")
        result = output["test-pack.AC-Test.json"]
        self.assertEqual(result["entries"], {"Example": {"name": "Example"}})
        self.assertEqual(result["folders"], {"Notes": "Notes"})
        files[path]["_key"] = "!items!M"
        with self.assertRaisesRegex(ValueError, "Niepoprawny dokument"):
            addons.extract(self.zip_module(data, files), "test-pack", "14.371", "8.7.2")

    def test_roll_table_text_before_and_after_foundry_14_migration(self):
        data = manifest()
        data["packs"][0].update(type="RollTable", path="packs/test")
        table = {"name": "Adjectives", "results": [
            {"type": "text", "range": [1, 1], "text": "Able"},
            {"type": "text", "range": [2, 2], "text": "Old", "description": "New"},
            {"type": "document", "range": [3, 3], "text": "Reference"},
        ]}
        archive = self.zip_module(data, {"packs/test.json": [table]})
        _, output = addons.extract(archive, "test-pack", "14.371", "8.7.2")
        self.assertEqual(output["test-pack.AC-Test.json"]["entries"]["Adjectives"]["results"],
                         {"1-1": {"description": "Able"}, "2-2": {"description": "New"}})

    def test_archive_roundtrip_checks_versions_hashes_and_local_changes(self):
        data = {**manifest(), "languages": [{"lang": "en", "path": "en.json"}], "download": "test"}
        archive = self.zip_module(data, {"en.json": {"a": "A"}, "packs/test.json": [{"name": "First"}]})
        catalog = self.root / "catalog.json"
        catalog.write_text(json.dumps({"active": {"test-pack": "unused"}}))
        target, snapshot = self.root / "out", self.root / "snapshot"
        args = ["--catalog", str(catalog), "--target", str(target)]
        online = [*args, "--pf2e-version", "8.7.2", "--foundry-version", "14.371", "--save-release", str(snapshot)]
        offline = [*args, "--archives", str(snapshot)]
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()), \
                patch.object(addons, "get_module", return_value=data), \
                patch.object(addons, "download", return_value=archive.read_bytes()) as download:
            self.assertEqual(addons.main(online), 0)
            self.assertEqual(addons.main(offline), 0)
            download.assert_called_once()
            ui = target / "en/modules/test-pack.json"
            self.assertEqual(json.loads(ui.read_bytes()), {"a": "A"})
            ui.write_text("custom")
            with self.assertRaisesRegex(ValueError, "Lokalna zmiana"):
                addons.save(target, {}, {}, {})
            self.assertTrue((target / "en/compendium/test-pack.AC-Test.json").exists())
            self.assertEqual(ui.read_text(), "custom")
            index = snapshot / "versions.json"
            versions = json.loads(index.read_bytes())
            versions["modules"]["test-pack"] = "2"
            index.write_text(json.dumps(versions))
            self.assertEqual(addons.main(offline), 1)
            versions["modules"]["test-pack"] = data["version"]
            index.write_text(json.dumps(versions))
            (snapshot / archive.name).write_bytes(archive.read_bytes() + b"x")
            self.assertEqual(addons.main(offline), 1)
            download.return_value = b"bad zip"
            self.assertEqual(addons.main(online), 1)
            self.assertEqual((snapshot / archive.name).read_bytes(), archive.read_bytes() + b"x")

    def test_version_bounds_and_pack_filter(self):
        data = manifest()
        self.assertEqual(addons.compatible_packs("test-pack", data, "14.371", "8.7.2"), data["packs"][:1])
        for foundry, system in [("14.359", "8.7.2"), ("15", "8.7.2"), ("14", "8.4.0")]:
            with self.subTest(foundry=foundry, system=system), self.assertRaises(addons.Incompatible):
                addons.compatible_packs("test-pack", data, foundry, system)
        data["relationships"]["systems"][0]["compatibility"]["maximum"] = "8.7.1"
        with self.assertRaises(addons.Incompatible):
            addons.compatible_packs("test-pack", data, "14.371", "8.7.2")

    def test_verified_system_and_pack_checks(self):
        for field, value in [("compatibility", {"verified": 13}), ("packs", []),
                             ("relationships", {"systems": [{"id": "sf2e"}]})]:
            with self.subTest(field=field), self.assertRaises(addons.Incompatible):
                addons.compatible_packs("test-pack", {**manifest(), field: value}, "14.371", "8.7.2")
        data = manifest()
        del data["relationships"]
        self.assertEqual(len(addons.compatible_packs("test-pack", data, "14.371", "8.7.2")), 1)
        data["packs"][0].pop("system")
        with self.assertRaises(addons.Incompatible):
            addons.compatible_packs("test-pack", data, "14.371", "8.7.2")

    def test_manifest_from_foundry_tracks_current_dropbox_link(self):
        html = (b'<a href="https://github.com/other/dependency/module.json">Dependency</a>'
                b'<a href="https://www.dropbox.com/test?x=3&amp;dl=1" title="Manifest Installation URL">New</a>'
                b'<a href="https://www.dropbox.com/old" title="Manifest Installation URL">Old</a>')
        with patch.object(addons, "download", side_effect=[html, b'{"id":"test-pack"}']) as download:
            self.assertEqual(addons.get_module("https://foundryvtt.com/packages/test-pack")["id"], "test-pack")
            self.assertEqual(download.call_args.args[0], "https://www.dropbox.com/test?x=3&dl=1")

    def test_embedded_documents_remain_in_order_and_folders_are_separate(self):
        records = {
            "!folders!F": {"name": "Notes", "_id": "F"},
            "!journal!J": {"name": "Journal", "_id": "J", "pages": ["B", "A"]},
            "!journal.pages!J.A": {"_id": "A", "name": "A"},
            "!journal.pages!J.B": {"_id": "B", "name": "B"},
        }
        docs, folders = addons.join_documents(records, "JournalEntry")
        self.assertEqual(len(docs), 1)
        self.assertEqual([p["name"] for p in docs[0]["pages"]], ["B", "A"])
        self.assertEqual(folders, [records["!folders!F"]])

    def test_nedb_last_record_wins(self):
        docs, _ = addons.read_nedb(b'{"_id":"A","name":"Old"}\n{"_id":"B"}\n'
                                    b'{"_id":"B","$$deleted":true}\n{"_id":"A","name":"New"}')
        self.assertEqual(docs, [{"_id": "A", "name": "New"}])

    def test_filename_and_pack_path_validation(self):
        for key in ("name", "path"):
            data = manifest()
            data["packs"][0][key] = "../../bad"
            with self.assertRaises(ValueError):
                addons.compatible_packs("test-pack", data, "14.371", "8.7.2")
        with self.assertRaises(ValueError):
            addons.compatible_packs("wrong-id", manifest(), "14.371", "8.7.2")

    def test_leveldb_fallback_for_old_dot_db_path(self):
        try:
            import plyvel
        except ImportError:
            self.skipTest("Test integracyjny wymaga plyvel")
        db_path = self.root / "source"
        with plyvel.DB(str(db_path), create_if_missing=True) as db:
            db.put(b"!items!A", b'{"_id":"A","name":"Sample","type":"feat"}')
        archive = self.root / "test-pack.zip"
        with zipfile.ZipFile(archive, "w") as z:
            z.writestr("build/module.json", json.dumps(manifest()))
            for path in db_path.iterdir():
                z.write(path, f"build/packs/test/{path.name}")
            z.writestr("build/packs/test/../../bad", "ignore")
        _, output = addons.extract(archive, "test-pack", "14.371", "8.7.2")
        self.assertEqual(output["test-pack.AC-Test.json"]["entries"]["Sample"]["name"], "Sample")
        self.assertFalse((self.root / "bad").exists())

    def test_cli_preserves_unmanaged_files_and_rejects_bad_archive(self):
        catalog = self.root / "modules.json"
        catalog.write_text(json.dumps({"active": {"test-pack": "unused"}}))
        args = ["--archives", str(self.root), "--catalog", str(catalog), "--target", str(self.root),
                "--pf2e-version", "8.7.2", "--foundry-version", "14.371"]
        archive = self.root / "test-pack.zip"
        with zipfile.ZipFile(archive, "w") as z:
            z.writestr("build/module.json", json.dumps(manifest()))
            z.writestr("build/packs/test.db", '{"name":"Test","type":"effect","_id":"D"}')
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(addons.main(args), 0)
            output = self.root / "en/compendium/test-pack.AC-Test.json"
            original = output.read_bytes()
            archive.write_bytes(b"not a zip")
            self.assertEqual(addons.main(args), 1)
            self.assertEqual(output.read_bytes(), original)
        unrelated = self.root / "en/compendium/my.files.json"
        unrelated.write_text("custom")
        output.write_text("custom")
        with self.assertRaises(ValueError):
            addons.save(self.root, {}, {})
        self.assertEqual(output.read_text(), "custom")
        output.write_bytes(original)
        addons.save(self.root, {}, {})
        self.assertFalse(output.exists())
        self.assertEqual(unrelated.read_text(), "custom")

    def test_module_only_catalogs(self):
        manifest = json.loads((addons.ROOT / "module.json").read_bytes())
        modules = {lang["path"] for lang in manifest["languages"] if "module" in lang}
        expected = {p.relative_to(addons.ROOT).as_posix() for p in (addons.ROOT / "lang/pl/modules").glob("*.json")}
        self.assertEqual(modules, expected)
        for lang in manifest["languages"]:
            if "module" in lang:
                self.assertEqual(lang["path"], f"lang/pl/modules/{lang['module']}.json")
                self.assertEqual(lang["system"], "pf2e")
        en, pl = ({p.name for p in (addons.ADDONS / locale / "compendium").glob("*.json")}
                  for locale in ("en", "pl"))
        self.assertEqual(en, pl)
        self.assertFalse(any(name.startswith("pf2e.") for name in en))

    def test_checked_in_catalog_and_hashes(self):
        config = json.loads((addons.ADDONS / "modules.json").read_bytes())
        sources = json.loads((addons.ADDONS / "sources.json").read_bytes())
        self.assertEqual(set(config["active"]), set(sources["modules"]))
        self.assertFalse(set(config["inactive"]) & set(sources["modules"]))
        paths = (addons.ADDONS / "en/compendium").glob("*.json")
        self.assertEqual({p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}, sources["files"])
        paths = (addons.ROOT / "lang/en/modules").glob("*.json")
        self.assertEqual({p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}, sources["interfaces"])
        packs = {name.split(".")[0] for name in sources["files"] if not name.endswith("._packs-folders.json")}
        ui = {Path(name).stem for name in sources["interfaces"]}
        self.assertEqual(packs | ui, set(config["active"]))


if __name__ == "__main__":
    unittest.main()
