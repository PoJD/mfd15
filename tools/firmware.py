"""The display's own firmware: what CANchecked offers, and whether its files are sound.

Read only, and nothing here talks to the display: `tools/odss.py version` and
`update` use it (`docs/odss-script.md`, *The display's firmware*).

CANchecked's downloads page links one Google Drive folder; in it are
`changelog.txt`, newest version first, and the two files of an over-the-air
update, `MFD15_v<version>_firmware.bin` and `MFD15_v<version>_oDSS.bin`
(21/12/2026). No checksums are published, so the files are checked by what
they are:

- the firmware is an ESP32 application image: its checksum and the SHA-256
  appended to it must hold, and the version must be written inside it;
- the oDSS file is the display's whole file system (SPIFFS): the size of the
  one installed before (a different size is a different partition, which
  over the air is not to be tried) and `/index.html` inside.
"""

from __future__ import annotations

import hashlib
import html
import json
import re
import struct
import urllib.request
from dataclasses import dataclass
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
RECORD = REPO / "tri" / "display.json"
STORE = Path.home() / ".mfd15" / "firmware"  # the files, never in git: CANchecked's

DOWNLOADS = "https://www.canchecked.de/downloads/downloads-mfd15-mfa20-gen2/"
FOLDER = "1BxCySwX9D1flO2XSblZiDqe5waTroRxw"  # the Drive folder the page linked, 21/12/2026
LISTING = "https://drive.google.com/embeddedfolderview?id={}"
FILE = "https://drive.google.com/uc?export=download&id={}"

# Earlier releases named the two files differently (device/fs); any other
# file of a version (a .flash, a "TRIoverwrite") is not for this update.
FIRMWARE_NAME = re.compile(r"MFD15_v(?P<version>\d+\.\d+[a-z]?\d*)_(firmware|device)\.bin", re.I)
FILESYSTEM_NAME = re.compile(r"MFD15_v(?P<version>\d+\.\d+[a-z]?\d*)_(odss|fs)\.bin", re.I)
VERSION = re.compile(r"^v?(\d+)\.(\d+)([a-z]?)(\d*)$", re.I)

MAX_FIRMWARE = 4 * 1024 * 1024  # bytes; 4.112's is 1 017 424


class FirmwareError(Exception):
    """Not safe to go on; nothing more is done."""


# --- versions -------------------------------------------------------------

def version_key(text: str) -> tuple:
    """4.112 > 4.110 > 4.101a > 4.101 > 4.100j; refuses what it cannot read."""
    m = VERSION.match(text.strip())
    if not m:
        raise FirmwareError(f"not a version: {text!r}")
    major, minor, letter, number = m.groups()
    return int(major), int(minor), letter.lower(), int(number or 0)


def major(text: str) -> int:
    return version_key(text)[0]


def changelog_versions(text: str) -> list[str]:
    """The versions the changelog names, in its order (newest first)."""
    return [m.group(1) for m in re.finditer(r"(?m)^v(\d+\.\d+[a-z]?\d*)\s*$", text)]


def changes_since(text: str, installed: str) -> str:
    """The changelog's entries newer than the installed version."""
    out, keep = [], False
    for line in text.splitlines():
        m = re.match(r"^v(\d+\.\d+[a-z]?\d*)\s*$", line)
        if m:
            keep = version_key(m.group(1)) > version_key(installed)
        if keep:
            out.append(line)
    return "\n".join(out).strip()


# --- the vendor's folder --------------------------------------------------

@dataclass
class Release:
    version: str
    changelog: str
    firmware: tuple[str, str]  # (file name, Drive id)
    filesystem: tuple[str, str]
    usb_notice: bool = False  # the page mentions a 5.x that goes on by USB only


def fetch(url: str, timeout: int = 60) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": "mfd15-odss-script"})
    with urllib.request.urlopen(request, timeout=timeout) as reply:
        return reply.read()


def listing(page: str) -> dict[str, str]:
    """{file name: Drive id} from the folder's embedded view."""
    files = {}
    for entry in re.findall(r'<div class="flip-entry".*?</a>', page, re.S):
        title = re.search(r'flip-entry-title">(.*?)</div>', entry, re.S)
        ident = re.search(r'/file/d/([\w-]+)/', entry)
        if title and ident:
            files[html.unescape(title.group(1)).strip()] = ident.group(1)
    return files


def folder_on_page(page: str) -> list[str]:
    """The Drive folders the page's "Firmware" section links (the page links
    others too: backgrounds, TRI files)."""
    m = re.search(r"<h2[^>]*>\s*Firmware\s*</h2>(.*?)(<h2|$)", page, re.S)
    if not m:
        return []
    return sorted(set(re.findall(r"drive\.google\.com/drive/folders/([\w-]+)", m.group(1))))


def usb_only_notice(page: str) -> bool:
    """The page says firmware 5.x exists and goes on by USB cable only
    (21/12/2026: "Das Update von 4.x+ auf 5.x+ kann nur per USB-Kabel ...")."""
    return bool(re.search(r"5\.x", page)) and "USB" in page


def release(files: dict[str, str], changelog: str) -> Release:
    """The newest release, only if the changelog and the files agree on it."""
    named = changelog_versions(changelog)
    if not named:
        raise FirmwareError("the changelog names no version")
    newest = named[0]
    if max(named, key=version_key) != newest:
        raise FirmwareError(f"the changelog's first version {newest} is not its newest")
    pick = {}
    for kind, pattern in (("firmware", FIRMWARE_NAME), ("filesystem", FILESYSTEM_NAME)):
        found = {n: i for n, i in files.items() if (m := pattern.fullmatch(n))}
        versions = {pattern.fullmatch(n)["version"] for n in found}
        if versions != {newest}:
            raise FirmwareError(f"the folder's {kind} files are of {sorted(versions) or 'none'},"
                                f" the changelog's newest is {newest}")
        if len(found) != 1:
            raise FirmwareError(f"{len(found)} {kind} files of {newest}: {sorted(found)}")
        pick[kind] = next(iter(found.items()))
    return Release(newest, changelog, pick["firmware"], pick["filesystem"])


def latest() -> Release:
    """CANchecked's newest release, from the page and the folder it links."""
    page = fetch(DOWNLOADS).decode("utf-8", "replace")
    folders = folder_on_page(page)
    if folders != [FOLDER]:
        raise FirmwareError(f"the downloads page's Firmware section links "
                            f"{folders or 'no'} Drive folder, not {FOLDER} alone: "
                            f"look at {DOWNLOADS} and update FOLDER")
    files = listing(fetch(LISTING.format(FOLDER)).decode("utf-8", "replace"))
    if "changelog.txt" not in files:
        raise FirmwareError("no changelog.txt in the folder")
    changelog = fetch(FILE.format(files["changelog.txt"])).decode("utf-8", "replace")
    rel = release(files, changelog)
    rel.usb_notice = usb_only_notice(page)
    return rel


# --- the files ------------------------------------------------------------

def check_firmware(data: bytes, version: str) -> None:
    """An ESP32 application image, whole, of this version."""
    if data[:1] == b"<" or b"<html" in data[:512].lower():
        raise FirmwareError("the firmware file is a web page, not an image")
    if not 64 * 1024 < len(data) <= MAX_FIRMWARE:
        raise FirmwareError(f"the firmware file has {len(data)} bytes")
    if data[0] != 0xE9:
        raise FirmwareError("the firmware file is not an ESP32 image (no 0xE9)")
    segments, position, checksum = data[1], 24, 0xEF
    if not 1 <= segments <= 16:
        raise FirmwareError(f"the firmware image says {segments} segments")
    for _ in range(segments):
        if position + 8 > len(data):
            raise FirmwareError("the firmware image is cut short")
        _, length = struct.unpack_from("<II", data, position)
        position += 8
        if position + length > len(data):
            raise FirmwareError("the firmware image is cut short")
        for byte in data[position:position + length]:
            checksum ^= byte
        position += length
    position += 15 - position % 16
    if position >= len(data) or data[position] != checksum:
        raise FirmwareError("the firmware image's checksum does not hold")
    position += 1
    if data[23] != 1:
        raise FirmwareError("the firmware image carries no SHA-256")
    if hashlib.sha256(data[:position]).digest() != data[position:position + 32]:
        raise FirmwareError("the firmware image's SHA-256 does not hold")
    if position + 32 != len(data):
        raise FirmwareError(f"{len(data) - position - 32} bytes after the firmware image")
    if not re.search(rb"(?<![\d.])" + re.escape(version.encode()) + rb"(?![\d.a-z])", data):
        raise FirmwareError(f"the firmware image does not name version {version}")


def check_filesystem(data: bytes, size: int) -> None:
    """A SPIFFS image of the installed partition's size, with oDSS in it."""
    if data[:1] == b"<" or b"<html" in data[:512].lower():
        raise FirmwareError("the oDSS file is a web page, not a file system")
    if len(data) != size:
        raise FirmwareError(f"the oDSS file has {len(data)} bytes, the installed one "
                            f"{size}: another partition; do not update over the air")
    if b"/index.html" not in data:
        raise FirmwareError("no /index.html in the oDSS file")


def filesystem_tris(data: bytes) -> list[str]:
    """The TRI files a file-system image carries, as oDSS lists them."""
    return sorted({m.decode() for m in re.findall(rb"/([A-Za-z0-9_-]{1,8}\.(?:TRI|TRX))(?![A-Za-z0-9])", data, re.I)})


def write_record(version: str, firmware_file: Path, fs_file: Path) -> None:
    RECORD.write_text(json.dumps({
        "firmware": version,
        "fs_size": fs_file.stat().st_size,
        "firmware_sha256": sha256(firmware_file),
        "fs_sha256": sha256(fs_file),
        "note": "The display's own firmware, written by tools/odss.py update after "
                "it read the version back from the display; the hashes are those of "
                "the two files it sent.",
    }, indent=2) + "\n", encoding="utf-8")


def download(rel: Release, record: dict) -> tuple[Path, Path]:
    """Both files into STORE/<version>, checked; the SHA-256 of each said."""
    folder = STORE / rel.version
    folder.mkdir(parents=True, exist_ok=True)
    paths = []
    for (name, ident), check in ((rel.firmware, lambda d: check_firmware(d, rel.version)),
                                 (rel.filesystem, lambda d: check_filesystem(d, record["fs_size"]))):
        data = fetch(FILE.format(ident), timeout=180)
        check(data)
        path = folder / name
        path.write_bytes(data)
        paths.append(path)
    (folder / "changelog.txt").write_text(rel.changelog, encoding="utf-8")
    return paths[0], paths[1]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_record() -> dict:
    return json.loads(RECORD.read_text(encoding="utf-8"))
