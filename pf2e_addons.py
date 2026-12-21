#!/usr/bin/env python3
"""Audyt i eksport kompendiów PF2e do katalogu dodatków Babele."""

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
    minimum, maximum = requirements.get("minimum"), requirements.get("maximum")
    current = version(current)
    if minimum and current + (0, 0) < version(minimum) + (0, 0):
        raise Incompatible(f"{label} wymaga co najmniej {minimum}")
    # W Foundry maximum = "14" obejmuje również np. "14.371".
    if maximum and current[:len(version(maximum))] > version(maximum):
        raise Incompatible(f"{label} obsługuje maksymalnie {maximum}")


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
    if not packs:
        raise Incompatible("brak kompendiów dla PF2e")
    names = set()
    for pack in packs:
        name, path = pack["name"], pack["path"].removeprefix("./")
        if not ID.fullmatch(name) or name in names:
            raise ValueError(f"Nieprawidłowa lub powtórzona nazwa paczki: {name}")
        names.add(name)
        if not all(ID.fullmatch(part) for part in path.removesuffix(".db").split("/")):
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
    # Niektóre manifesty nadal wskazują *.db, chociaż wydanie zawiera już LevelDB.
    if path.endswith(".db") and path in archive.namelist():
        return read_nedb(archive.read(path))

    try:
        import plyvel
    except ImportError as exc:
        raise RuntimeError("Do odczytu LevelDB potrzebny jest pakiet plyvel") from exc

    prefix = path.removesuffix(".db") + "/"
    with tempfile.TemporaryDirectory() as work:
        for entry in archive.infolist():
            if entry.filename.startswith(prefix):
                filename = entry.filename[len(prefix):]
                if DATABASE_FILE.fullmatch(filename):
                    with (Path(work) / filename).open("xb") as file:
                        file.write(archive.read(entry))
        current = (Path(work) / "CURRENT").read_bytes()
        if not re.fullmatch(rb"MANIFEST-[0-9]+\n", current):
            raise ValueError(f"Uszkodzony plik CURRENT w {path}")
        try:
            with plyvel.DB(work, create_if_missing=False, paranoid_checks=True) as db:
                records = {key.decode(): json.loads(data) for key, data in db}
        except plyvel.Error as error:
            raise ValueError(f"Nie można odczytać LevelDB {path}: {error}") from error
    return join_documents(records, pack["type"])


def extract(archive_path, module, foundry, pf2e, expected_version=None):
    """Używaj manifestu dostarczonego w ZIP. Ścieżki mogą się różnić od instalacyjnych."""
    from pf2e import build_pack

    with zipfile.ZipFile(archive_path) as archive:
        if sum(item.file_size for item in archive.infolist()) > 4 * MAX_ARCHIVE:
            raise ValueError("Zbyt duże archiwum po rozpakowaniu")
        manifests = [p for p in archive.namelist() if re.fullmatch(r"(?:[\w.-]+/)*module\.json", p)]
        if len(manifests) != 1:
            raise ValueError("Oczekiwano jednego manifestu w archiwum")
        path = manifests[0]
        manifest = json.loads(archive.read(path))
        if expected_version and manifest["version"] != expected_version:
            raise ValueError("Wersje manifestu i archiwum są różne")
        packs = compatible_packs(module, manifest, foundry, pf2e)
        catalogs = {}
        for pack in packs:
            docs, folders = read_pack(archive, path.removesuffix("module.json"), pack)
            if not docs:
                raise ValueError(f"Puste kompendium {pack['name']}")
            catalog = build_pack(docs, pack["label"], folders=folders, document_type=pack["type"])
            if len(catalog["entries"]) != len(docs):
                raise ValueError(f"Niekompletny eksport {pack['name']}")
            catalogs[f"{module}.{pack['name']}.json"] = catalog
    return manifest, catalogs


def process(module, url, foundry, pf2e, args):
    with tempfile.TemporaryDirectory() as work:
        expected = None
        if args.archives:
            archive = args.archives / f"{module}.zip"
        else:
            remote = get_module(url)
            packs = compatible_packs(module, remote, foundry, pf2e)
            if args.audit:
                return remote, len(packs)
            expected = remote["version"]
            archive = Path(work) / "module.zip"
            archive.write_bytes(download(remote["download"], MAX_ARCHIVE))
        return extract(archive, module, foundry, pf2e, expected)


def json_bytes(data):
    return (json.dumps(data, ensure_ascii=False, indent=4) + "\n").encode()


def save(target, versions, catalogs):
    """Aktualizuje tylko EN i indeks. Chroni cudze pliki przed usunięciem."""
    directory = target / "en" / "compendium"
    directory.mkdir(parents=True, exist_ok=True)
    index = target / "sources.json"
    previous = json.loads(index.read_bytes()).get("files", {}) if index.exists() else {}
    output = {name: json_bytes(catalog) for name, catalog in sorted(catalogs.items())}
    for name in previous.keys() | output.keys():
        if not re.fullmatch(r"[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.json", name):
            raise ValueError(f"Nieprawidłowa nazwa w indeksie: {name}")
        path = directory / name
        if path.exists():
            content = path.read_bytes()
            if content != output.get(name) and hashlib.sha256(content).hexdigest() != previous.get(name):
                raise ValueError(f"Lokalna zmiana w {path}. Zapisz ją przed synchronizacją.")
    files = {name: hashlib.sha256(data).hexdigest() for name, data in output.items()}
    with tempfile.TemporaryDirectory(dir=target) as work:
        stage = Path(work)
        for name, content in output.items():
            (stage / name).write_bytes(content)
        (stage / index.name).write_bytes(json_bytes({**versions, "files": files}))
        for name in output:
            (stage / name).replace(directory / name)
        for name in previous.keys() - output.keys():
            (directory / name).unlink(missing_ok=True)
        (stage / index.name).replace(index)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", type=Path, default=ADDONS, help="katalog docelowy (domyślnie translation_addons)")
    parser.add_argument("--catalog", type=Path, default=ADDONS / "modules.json", help="lista źródeł")
    parser.add_argument("--pf2e-version", help="wersja PF2e, domyślnie najnowsza stabilna")
    parser.add_argument("--foundry-version", help="wersja Foundry, domyślnie z system.json PF2e")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--audit", action="store_true", help="sprawdź też wyłączone źródła, bez zapisu")
    mode.add_argument("--archives", type=Path, help="użyj lokalnych archiwów <id>.zip")
    args = parser.parse_args(argv)
    foundry, pf2e = args.foundry_version, args.pf2e_version
    if not (pf2e and foundry):
        from pf2e import get_manifest, get_release
        system = get_manifest(get_release(f"pf2e-{pf2e}" if pf2e else None))
        pf2e = system["version"]
        foundry = foundry or system["compatibility"]["verified"]
    print(f"Foundry {foundry} • PF2e {pf2e}")
    sources = json.loads(args.catalog.read_bytes())
    active = sources["active"]
    inactive = sources.get("inactive", {})
    if not active or active.keys() & inactive.keys():
        raise ValueError("Katalog aktywnych źródeł jest pusty lub zawiera wyłączone pozycje")
    selected = active | inactive if args.audit else active
    if not all(ID.fullmatch(key) for key in selected):
        raise ValueError("Niepoprawny identyfikator dodatku")
    errors = 0
    catalogs, modules = {}, {}
    with ThreadPoolExecutor(max_workers=4) as executor:
        tasks = {executor.submit(process, key, url, foundry, pf2e, args): key
                 for key, url in selected.items()}
        for future in as_completed(tasks):
            module = tasks[future]
            try:
                manifest, result = future.result()
                count = result if args.audit else len(result)
                print(f"{module} {manifest['version']} • kompendia PF2e: {count}")
                if module in inactive:
                    print(f"{module} można ponownie sprawdzić i włączyć")
                    errors += 1
                elif not args.audit:
                    catalogs.update(result)
                    modules[module] = manifest["version"]
            except Incompatible as exc:
                print(f"{module} pominięty • {exc}")
                errors += module in active
            except (OSError, ValueError, KeyError, TypeError, RuntimeError, zipfile.BadZipFile) as exc:
                print(f"{module} • {exc}", file=sys.stderr)
                errors += 1
    if errors:
        print(f"Do sprawdzenia: {errors}. Nie zapisano zmian.", file=sys.stderr)
        return 1
    if not args.audit:
        save(args.target, {"foundry": foundry, "pf2e": pf2e, "modules": dict(sorted(modules.items()))}, catalogs)
        print(f"Zapisano {len(catalogs)} kompendiów z {len(modules)} modułów.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError) as error:
        sys.exit(str(error))
