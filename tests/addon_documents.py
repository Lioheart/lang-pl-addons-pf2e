"""Przekazuje do testu Babele surowe dokumenty z tych samych archiwów co eksport EN."""

import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from pf2e_addons import compatible_packs, read_pack


def main(directory):
    sources = json.loads((ROOT / "translation_addons/sources.json").read_bytes())
    for module, version in sources["modules"].items():
        with zipfile.ZipFile(directory / (module + ".zip")) as archive:
            path, = [name for name in archive.namelist() if re.fullmatch(r"(?:[\w.-]+/)*module\.json", name)]
            manifest = json.loads(archive.read(path))
            if version != manifest["version"]:
                raise ValueError(f"{module} – inne wydanie niż w translation_addons/sources.json")
            for meta in compatible_packs(module, manifest, sources["foundry"], sources["pf2e"]):
                docs, _ = read_pack(archive, path.removesuffix("module.json"), meta)
                print(json.dumps({"meta": meta, "id": module + "." + meta["name"], "docs": docs}))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
