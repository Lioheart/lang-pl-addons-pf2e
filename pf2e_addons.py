#!/usr/bin/env python3
"""Audyt, pobieranie słowników Foundry i eksport kompendiów PF2e do Babele."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import tempfile
import zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent
ADDONS = ROOT / "translation_addons"
# Eksporter współdzieli z tłumaczeniem systemu format katalogów Babele.
sys.path.insert(0, str(ROOT.parent / "lang-pl-pf2e"))
ID = re.compile(r"[A-Za-z0-9_-]+")
DATABASE_FILE = re.compile(r"CURRENT|MANIFEST-[0-9]+|[0-9]+\.(?:ldb|log|sst)")
COLLECTIONS = {
    "Actor": "actors", "Item": "items", "JournalEntry": "journal",
    "Macro": "macros", "RollTable": "tables",
}
MAX_MANIFEST = 2 * 1024**2
MAX_ARCHIVE = 256 * 1024**2


class Incompatible(ValueError):
    """Pakiet nie spełnia warunków eksportu."""


def version(value) -> tuple[int, ...]:
    if not re.fullmatch(r"[0-9]+(?:\.[0-9]+){0,2}", str(value)):
        raise ValueError(f"Niepoprawny numer wersji: {value!r}")
    return tuple(map(int, str(value).split(".")))


def check_range(label, current, requirements):
    requirements = requirements or {}
    minimum, maximum = requirements.get("minimum"), requirements.get("maximum")
    current = version(current)
    if minimum and (current + (0, 0))[:3] < (version(minimum) + (0, 0))[:3]:
        raise Incompatible(f"{label} wymaga co najmniej {minimum}")
    # W Foundry maximum = "14" obejmuje również np. "14.371".
    if maximum and current[:len(version(maximum))] > version(maximum):
        raise Incompatible(f"{label} obsługuje maksymalnie {maximum}")


def language_paths(manifest):
    """Foundry może zarejestrować kilka plików EN, także dla różnych systemów."""
    paths = []
    for language in manifest.get("languages", []):
        if language.get("lang") != "en" or language.get("system") not in (None, "pf2e"):
            continue
        if language.get("module") not in (None, manifest["id"]):
            continue
        path = language["path"].removeprefix("./")
        if not re.fullmatch(r"(?:[\w-]+/)*[\w-]+(?:\.[\w-]+)*\.json", path):
            raise ValueError(f"Niepoprawna ścieżka słownika: {path!r}")
        paths.append(path)
    return paths


def language_sources(archive, root, manifest):
    """Zachowaj zagnieżdżenie i kropki w kluczach. Nie nadpisuj różnych wartości."""
    def merge(output, entries):
        for key, value in entries:
            if key in output and isinstance(output[key], dict) and isinstance(value, dict):
                merge(output[key], value.items())
            elif key in output and output[key] != value:
                raise ValueError(f"Sprzeczne wartości klucza językowego {key!r}")
            else:
                output[key] = value
        return output

    result = {}
    for path in language_paths(manifest):
        raw = archive.read(root + path)
        data = json.loads(raw, object_pairs_hook=lambda pairs: merge({}, pairs))
        if not isinstance(data, dict):
            raise ValueError(f"{path}: oczekiwano słownika językowego")
        merge(result, data.items())
    return result


def compatible_packs(module, manifest, foundry, pf2e):
    if manifest.get("id") != module or not manifest.get("version"):
        raise ValueError("Identyfikator lub wersja manifestu nie pasuje do katalogu")
    core = manifest.get("compatibility", {})
    check_range("Foundry", foundry, core)
    verified = core.get("verified")
    if not verified or version(verified)[0] < version(foundry)[0]:
        raise Incompatible(f"brak potwierdzenia dla Foundry {foundry} (verified = {verified})")

    systems = manifest.get("relationships", {}).get("systems", [])
    system = next((s for s in systems if s.get("id") == "pf2e"), None)
    if systems and not system:
        raise Incompatible("moduł przeznaczony dla innego systemu")
    if system:
        check_range("PF2e", pf2e, system.get("compatibility", {}))

    packs = [p for p in manifest.get("packs", [])
             if p.get("system") == "pf2e" or (system and not p.get("system"))]
    if not packs and not language_paths(manifest):
        raise Incompatible("brak kompendiów PF2e i słownika EN")
    names = set()
    for pack in packs:
        name, path = pack["name"], pack["path"].removeprefix("./")
        if not ID.fullmatch(name) or name in names:
            raise ValueError(f"Nieprawidłowa lub powtórzona nazwa paczki: {name}")
        names.add(name)
        if not all(ID.fullmatch(part) for part in path.removesuffix(".db").removesuffix(".json").split("/")):
            raise ValueError(f"Nieprawidłowa ścieżka paczki: {path}")
        if pack["type"] not in COLLECTIONS:
            raise ValueError(f"Nieobsługiwany typ kompendium: {pack['type']}")
    return packs


class FoundryManifest(HTMLParser):
    """Znajduje aktualny manifest w katalogu Foundry (również dla Dropbox)."""

    url = None

    def handle_starttag(self, tag, attrs):
        link = dict(attrs)
        if tag == "a" and link.get("title") == "Manifest Installation URL" and not self.url:
            self.url = link.get("href")


def download(url, limit):
    parsed = urlparse(url)
    if parsed.scheme != "https" or parsed.hostname not in {
        "foundryvtt.com", "github.com", "raw.githubusercontent.com", "www.dropbox.com",
    }:
        raise ValueError("Niedozwolony adres źródłowy")
    req = Request(url, headers={"User-Agent": "lang-pl-pf2e/1"})
    with urlopen(req, timeout=60) as response:
        if urlparse(response.url).scheme != "https":
            raise ValueError("Przekierowanie poza HTTPS")
        content = response.read(limit + 1)
    if len(content) > limit:
        raise ValueError("Przekroczony rozmiar pobranego pliku")
    return content


def get_module(url):
    if url.startswith("https://foundryvtt.com/packages/"):
        page = FoundryManifest()
        page.feed(download(url, MAX_MANIFEST).decode())
        if not page.url:
            raise ValueError("Brak odnośnika do manifestu w katalogu Foundry")
        url = page.url
    return json.loads(download(url, MAX_MANIFEST))


def join_documents(records, document_type):
    """Foundry przechowuje m.in. strony dziennika pod kluczem !journal.pages!id.id."""
    collection = COLLECTIONS[document_type]
    documents, folders = [], []
    for key, document in records.items():
        if key.startswith("!folders!"):
            folders.append(document)
        if not key.startswith(f"!{collection}!"):
            continue
        for field in ("items", "pages", "results"):
            children = document.get(field)
            if isinstance(children, list):
                prefix = f"!{collection}.{field}!{document['_id']}."
                document[field] = [records[prefix + child] if isinstance(child, str)
                                   else child for child in children]
        documents.append(document)
    return documents, folders


def read_nedb(content):
    """Stary format *.db. Ostatni zapis dokumentu zastępuje wcześniejszy."""
    documents = {}
    for line in content.splitlines():
        if not line.strip():
            continue
        record = json.loads(line)
        if "_id" in record:
            if record.get("$$deleted"):
                documents.pop(record["_id"], None)
            else:
                documents[record["_id"]] = record
    return list(documents.values()), []


def read_pack(archive, root, pack):
    path = root + pack["path"].removeprefix("./")
    files = set(archive.namelist())
    # Odpowiednik json-assets.zip z pf2e.py.
    base = path.removesuffix(".json").removesuffix(".db")
    if base + ".json" in files:
        docs = json.loads(archive.read(base + ".json"))
        folder_path = base + "_folders.json"
        folders = json.loads(archive.read(folder_path)) if folder_path in files else []
        if not isinstance(docs, list) or not isinstance(folders, list):
            raise ValueError(f"Niepoprawne dane JSON w {base}")
        return docs, folders
    # Niektóre manifesty nadal wskazują *.db, chociaż wydanie zawiera już LevelDB.
    if path.endswith(".db") and path in files:
        return read_nedb(archive.read(path))

    prefix = path.removesuffix(".db") + "/"
    current = archive.read(prefix + "CURRENT") if prefix + "CURRENT" in files else b""
    if current and not re.fullmatch(rb"MANIFEST-[0-9]+\n", current):
        raise ValueError(f"Uszkodzony plik CURRENT w {path}")
    if not current or prefix + current.decode().strip() not in files:
        # RPG Numbers 14.1.8 zawiera źródła, ale brakuje pliku MANIFEST LevelDB.
        docs, folders, seen = [], [], set()
        for name in sorted(files):
            if not name.startswith(prefix + "_source/") or not name.endswith(".json"):
                continue
            doc = json.loads(archive.read(name))
            key = doc.get("_key", "")
            if not doc.get("_id") or key in seen:
                raise ValueError(f"Brak lub powtórzenie identyfikatora w {name}")
            seen.add(key)
            if key == f"!folders!{doc['_id']}":
                folders.append(doc)
            elif key == f"!{COLLECTIONS[pack['type']]}!{doc['_id']}":
                docs.append(doc)
            else:
                raise ValueError(f"Niepoprawny dokument w {name}")
        if docs:
            return docs, folders
        raise ValueError(f"Niekompletna baza LevelDB i brak źródeł JSON w {path}")

    try:
        import plyvel
    except ImportError as exc:
        raise RuntimeError("Do odczytu LevelDB potrzebny jest pakiet plyvel") from exc

    with tempfile.TemporaryDirectory() as work:
        for entry in archive.infolist():
            if entry.filename.startswith(prefix):
                filename = entry.filename[len(prefix):]
                if DATABASE_FILE.fullmatch(filename):
                    with (Path(work) / filename).open("xb") as file:
                        file.write(archive.read(entry))
        try:
            with plyvel.DB(work, create_if_missing=False, paranoid_checks=True) as db:
                records = {key.decode(): json.loads(data) for key, data in db}
        except plyvel.Error as error:
            raise ValueError(f"Nie można odczytać LevelDB {path}: {error}") from error
    return join_documents(records, pack["type"])


def pack_folders(manifest, packs):
    """Uwzględnij wyłącznie gałęzie zawierające eksportowane paczki."""
    names = {pack["name"] for pack in packs}

    def visit(folders):
        result = set()
        for folder in folders:
            children = visit(folder.get("folders", []))
            if children or names.intersection(folder.get("packs", [])):
                result.update(children)
                result.add(folder["name"])
        return result

    return {key: key for key in sorted(visit(manifest.get("packFolders", [])))}


def extract(archive_path, module, foundry, pf2e, expected_version=None, *, include_ui=False):
    """Używaj manifestu dostarczonego w ZIP. Ścieżki mogą się różnić od instalacyjnych."""
    from pf2e import build_pack, _documents

    with zipfile.ZipFile(archive_path) as archive:
        if sum(item.file_size for item in archive.infolist()) > 4 * MAX_ARCHIVE:
            raise ValueError("Zbyt duże archiwum po rozpakowaniu")
        if len(archive.namelist()) != len(set(archive.namelist())):
            raise ValueError("Powtórzona ścieżka w archiwum")
        manifests = [p for p in archive.namelist() if re.fullmatch(r"(?:[\w.-]+/)*module\.json", p)]
        if len(manifests) != 1:
            raise ValueError("Oczekiwano jednego manifestu w archiwum")
        path = manifests[0]
        manifest = json.loads(archive.read(path))
        if expected_version is not None and manifest["version"] != expected_version:
            raise ValueError("Wersje manifestu i archiwum są różne")
        packs = compatible_packs(module, manifest, foundry, pf2e)
        root = path.removesuffix("module.json")
        catalogs, sources = {}, {}
        for pack in sorted(packs, key=lambda p: p["type"] != "Item"):
            docs, folders = read_pack(archive, root, pack)
            if not docs:
                raise ValueError(f"Puste kompendium {pack['name']}")
            if any(not isinstance(doc, dict) or not doc.get("name") for doc in docs):
                raise ValueError(f"Niepoprawny dokument w {pack['name']}")
            if pack["type"] == "RollTable":
                # Foundry 14 przenosi tekst wyników do description dopiero
                # przy migracji świata. W archiwum Workbench jest jeszcze text.
                for doc in docs:
                    for row in doc.get("results") or []:
                        if row.get("type") in ("text", 0) and row.get("text") and not row.get("description"):
                            row["description"] = row["text"]
            catalog = build_pack(docs, pack["label"], folders=folders,
                                 document_type=pack["type"], sources=sources)
            if len(catalog["entries"]) != len(docs):
                raise ValueError(f"Niekompletny eksport {pack['name']}")
            catalogs[f"{module}.{pack['name']}.json"] = catalog
            if pack["type"] == "Item":
                for key, doc in _documents(docs):
                    if doc.get("_id"):
                        uuid = f"Compendium.{module}.{pack['name']}.Item.{doc['_id']}"
                        sources[uuid] = catalog["entries"][key]
        if folders := pack_folders(manifest, packs):
            catalogs[f"{module}._packs-folders.json"] = {"entries": folders}
        if include_ui:
            ui = language_sources(archive, root, manifest)
            if language_paths(manifest) and not ui:
                raise ValueError("Pusty słownik interfejsu")
            return manifest, catalogs, ui
    return manifest, catalogs


def archive_hash(path):
    digest = hashlib.sha256()
    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024**2), b""):
            digest.update(chunk)
    return digest.hexdigest()


def process(module, url, foundry, pf2e, args, saved, staging):
    filename = f"{module}.zip"
    if args.archives:
        archive = args.archives / filename
        expected = saved["modules"][module] if "modules" in saved else None
        if "archives" in saved and archive_hash(archive) != saved["archives"][filename]:
            raise ValueError(f"Błędna suma kontrolna {filename}")
    else:
        remote = get_module(url)
        try:
            packs = compatible_packs(module, remote, foundry, pf2e)
        except Incompatible as exc:
            raise Incompatible(f"wersja {remote['version']} • {exc}") from exc
        if args.audit:
            return remote, len(packs), bool(language_paths(remote))
        expected = remote["version"]
        archive = staging / filename
        archive.write_bytes(download(remote["download"], MAX_ARCHIVE))
    result = extract(archive, module, foundry, pf2e, expected, include_ui=True)
    if not args.archives and not args.save_release:
        archive.unlink()
    return result


def json_bytes(data, indent=4):
    return (json.dumps(data, ensure_ascii=False, indent=indent) + "\n").encode()


def save(target, versions, catalogs, dictionaries=None):
    """Przed zapisem sprawdź oba zestawy EN, także pliki wycofane z katalogu."""
    index = target / "sources.json"
    previous = json.loads(index.read_bytes()) if index.exists() else {}
    lang = ROOT / "lang" if target.resolve() == ADDONS.resolve() else target
    groups = [
        ("files", target / "en/compendium", catalogs, r"[\w-]+\.[\w-]+\.json", 4),
        ("interfaces", lang / "en/modules", dictionaries or {}, r"[\w-]+\.json", 2),
    ]
    info = dict(versions)
    changes, obsolete = {}, []
    for field, directory, data, pattern, indent in groups:
        old = previous.get(field, {})
        output = {name: json_bytes(item, indent) for name, item in sorted(data.items())}
        info[field] = {name: hashlib.sha256(raw).hexdigest() for name, raw in output.items()}
        for name in old.keys() | output.keys():
            if not re.fullmatch(pattern, name, re.ASCII):
                raise ValueError(f"Nieprawidłowa nazwa w indeksie: {name}")
            path = directory / name
            if path.exists():
                content = path.read_bytes()
                if output.get(name) == content:
                    continue
                if hashlib.sha256(content).hexdigest() != old.get(name):
                    raise ValueError(f"Lokalna zmiana w {path}. Zapisz ją przed synchronizacją.")
            if name in output:
                changes[path] = output[name]
            elif path.exists():
                obsolete.append(path)

    changes[index] = json_bytes(info)
    target.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=target) as work:
        staged = {}
        for path, content in changes.items():
            path.parent.mkdir(parents=True, exist_ok=True)
            staged[path] = Path(work) / str(len(staged))
            staged[path].write_bytes(content)
        for path in obsolete:
            path.unlink()
        for path, temp in staged.items():
            temp.replace(path)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", type=Path, default=ADDONS,
                        help="katalog do eksportu (poza repozytorium oba zestawy trafiają do en/)")
    parser.add_argument("--catalog", type=Path, default=ADDONS / "modules.json", help="lista źródeł")
    system = parser.add_mutually_exclusive_group()
    system.add_argument("--pf2e-version", help="wersja PF2e, domyślnie najnowsza stabilna")
    system.add_argument("--tag", help="tag stabilnego systemu, np. pf2e-8.7.2")
    parser.add_argument("--foundry-version", help="wersja Foundry, domyślnie z system.json PF2e")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--audit", action="store_true", help="sprawdź też wyłączone źródła, bez zapisu")
    mode.add_argument("--archives", type=Path, help="użyj lokalnych archiwów <id>.zip, bez internetu")
    mode.add_argument("--save-release", type=Path, help="zachowaj archiwa i wersje do eksportu offline")
    args = parser.parse_args(argv)
    foundry, pf2e = args.foundry_version, args.pf2e_version
    saved = {}
    if args.archives:
        if args.tag:
            parser.error("--archives wyklucza --tag")
        snapshot = args.archives / "versions.json"
        if snapshot.exists():
            saved = json.loads(snapshot.read_bytes())
            foundry, pf2e = foundry or saved["foundry"], pf2e or saved["pf2e"]
        if not (pf2e and foundry):
            parser.error("Podaj --pf2e-version i --foundry-version lub użyj archiwów z --save-release")
    elif not (pf2e and foundry):
        from pf2e import get_manifest, get_release
        release = get_release(f"pf2e-{pf2e}" if pf2e else args.tag)
        manifest = get_manifest(release)
        pf2e = manifest["version"]
        foundry = foundry or manifest["compatibility"]["verified"]
    version(foundry)
    version(pf2e)
    print(f"Foundry {foundry} • PF2e {pf2e}")
    sources = json.loads(args.catalog.read_bytes())
    active = sources["active"]
    inactive = sources.get("inactive", {})
    if not active or active.keys() & inactive.keys():
        raise ValueError("Katalog aktywnych źródeł jest pusty lub zawiera wyłączone pozycje")
    selected = active | inactive if args.audit else active
    if not all(ID.fullmatch(key) for key in selected):
        raise ValueError("Niepoprawny identyfikator dodatku")
    if args.save_release:
        args.save_release.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=args.save_release) as work:
        return export(args, foundry, pf2e, selected, active, saved, Path(work))


def export(args, foundry, pf2e, selected, active, saved, staging):
    errors = 0
    catalogs, dictionaries, modules = {}, {}, {}
    with ThreadPoolExecutor(max_workers=4) as executor:
        tasks = {executor.submit(process, key, url, foundry, pf2e, args, saved, staging): key
                 for key, url in selected.items()}
        for future in as_completed(tasks):
            module = tasks[future]
            try:
                manifest, result, ui = future.result()
                count = result if args.audit else sum(not n.endswith("._packs-folders.json") for n in result)
                print(f"{module} {manifest['version']} • kompendia PF2e: {count} • interfejs EN: {'tak' if ui else 'brak'}")
                if module not in active:
                    print(f"{module} można ponownie sprawdzić i włączyć")
                    errors += 1
                elif not args.audit:
                    catalogs.update(result)
                    if ui:
                        dictionaries[f"{module}.json"] = ui
                    modules[module] = manifest["version"]
            except Incompatible as exc:
                print(f"{module} pominięty • {exc}")
                errors += module in active
            except (OSError, ValueError, KeyError, TypeError, RuntimeError, zipfile.BadZipFile) as exc:
                print(f"{module} • {exc}", file=sys.stderr)
                errors += 1
    if errors:
        print(f"Do sprawdzenia: {errors}. Nie zaktualizowano tłumaczeń.", file=sys.stderr)
        return 1
    if not args.audit:
        versions = {"foundry": foundry, "pf2e": pf2e, "modules": dict(sorted(modules.items()))}
        if args.save_release:
            archives = sorted(staging.glob("*.zip"))
            hashes = {path.name: archive_hash(path) for path in archives}
            index = staging / "versions.json"
            index.write_bytes(json_bytes({**versions, "archives": hashes}))
        save(args.target, versions, catalogs, dictionaries)
        if args.save_release:
            for path in [*archives, index]:
                path.replace(args.save_release / path.name)
        print(f"Zapisano {len(catalogs)} plików Babele i {len(dictionaries)} słowników z {len(modules)} modułów.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, zipfile.BadZipFile) as error:
        sys.exit(str(error))
