"""Build the two release archives and their SHA-256 checksums using Python 3."""

import hashlib
import io
import json
from pathlib import Path
from zipfile import ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[1]
INSTALL_FILES = ("manifest.json", "rules.json", "LICENSE", "README.md")
SOURCE_FILES = INSTALL_FILES + (
    ".gitattributes",
    ".gitignore",
    "scripts/package_release.py",
)


def make_archive(files, prefix=""):
    output = io.BytesIO()
    with ZipFile(output, "w") as archive:
        for name in sorted(files):
            # Fix timestamps and permissions so the same sources give the same ZIP.
            entry = ZipInfo(prefix + name, date_time=(1980, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, (ROOT / name).read_bytes())
    return output.getvalue()


def main():
    version = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))["version"]
    base = "edge-jiaowu-" + version
    packages = {
        base + "-edge.zip": make_archive(INSTALL_FILES),
        base + "-source.zip": make_archive(SOURCE_FILES, base + "/"),
    }

    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    checksums = []
    for name, data in packages.items():
        (dist / name).write_bytes(data)
        checksums.append(hashlib.sha256(data).hexdigest() + "  " + name)
    (dist / "SHA256SUMS.txt").write_bytes(("\n".join(checksums) + "\n").encode("ascii"))
    print("\n".join(checksums))


if __name__ == "__main__":
    main()
