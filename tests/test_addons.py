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
        self.assertEqual({name.split(".")[0] for name in sources["files"]}, set(config["active"]))


if __name__ == "__main__":
    unittest.main()
