"""Add a built Resource Monitor package and its matching source ZIP to the catalog."""

import argparse
import fcntl
import hashlib
import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = "Jellyfin.Plugin.ResourceMonitor"


def add_release(package, source, changelog):
    manifest_path = ROOT / "manifest.json"
    catalog = json.loads(manifest_path.read_text())
    plugin, = catalog
    with ZipFile(package) as archive:
        meta = json.loads(archive.read("meta.json"))
        version = meta["version"]
        if not re.fullmatch(r"(0|[1-9][0-9]*)(\.(0|[1-9][0-9]*)){3}", version):
            raise ValueError("Expected a four-part numeric plugin version")
        versions = plugin["versions"]
        latest = max(tuple(map(int, item["version"].split("."))) for item in versions)
        if tuple(map(int, version.split("."))) <= latest:
            raise ValueError(f"{version} already exists or is older than the latest release. Bump the project version.")
        if (meta["guid"], meta["name"]) != (plugin["guid"], plugin["name"]):
            raise ValueError("The package must retain the installed plugin's GUID and name")
        assemblies = meta.get("assemblies", [])
        if f"{PLUGIN}.dll" not in assemblies or not set(assemblies).issubset(archive.namelist()):
            raise ValueError("The package must include every startup DLL declared in meta.json")
        if archive.testzip():
            raise ValueError("The installable ZIP failed its integrity check")

    with ZipFile(source) as archive:
        project = ElementTree.fromstring(archive.read(f"src/{PLUGIN}/{PLUGIN}.csproj"))
        if project.findtext("./PropertyGroup/Version") != version or archive.testzip():
            raise ValueError("Supply an intact source ZIP for the same version")

    filename = f"{PLUGIN}_{version}.zip"
    destination = ROOT / "packages" / filename
    source_destination = ROOT / "source" / f"{PLUGIN}_{version}-source.zip"
    if destination.exists() or source_destination.exists():
        raise ValueError("A release archive already exists for this version")

    with TemporaryDirectory(dir=ROOT) as staging:
        stage = Path(staging)
        binary = package.read_bytes()
        (stage / "package.zip").write_bytes(binary)
        (stage / "source.zip").write_bytes(source.read_bytes())
        versions.insert(0, {
            "version": version,
            "changelog": changelog,
            "targetAbi": meta["targetAbi"],
            "sourceUrl": versions[0]["sourceUrl"].rsplit("/", 1)[0] + "/" + filename,
            "checksum": hashlib.md5(binary, usedforsecurity=False).hexdigest(),
            "timestamp": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        })
        new_manifest = stage / "manifest.json"
        new_manifest.write_text(json.dumps(catalog, indent=2, ensure_ascii=False) + "\n")
        # Link complete archives without overwriting existing files. Expose the catalog last.
        created = []
        try:
            for name, target in [("package.zip", destination), ("source.zip", source_destination)]:
                os.link(stage / name, target)
                created.append(target)
            new_manifest.replace(manifest_path)
        except OSError:
            for target in created:
                target.unlink()
            raise


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package", type=Path)
    parser.add_argument("source", type=Path)
    parser.add_argument("changelog")
    args = parser.parse_args()
    # Concurrent catalog updates must read the latest version while holding the same lock.
    directory = os.open(ROOT, os.O_RDONLY)
    try:
        fcntl.flock(directory, fcntl.LOCK_EX)
        add_release(args.package, args.source, args.changelog)
    finally:
        os.close(directory)
