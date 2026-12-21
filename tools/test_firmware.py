"""The checks tools/odss.py update relies on before it writes the display's firmware."""

import hashlib
import struct
import unittest

import firmware as fw


def image(version: str = "4.113", segments=(b"\x11" * 70000, b"\x22" * 3000 + b"v" + b"4.113")) -> bytes:
    """A made-up ESP32 application image with its checksum and SHA-256."""
    segments = tuple(s.replace(b"4.113", version.encode()) for s in segments)
    header = bytearray(24)
    header[0], header[1], header[23] = 0xE9, len(segments), 1
    body, checksum = bytes(header), 0xEF
    for data in segments:
        body += struct.pack("<II", 0x3F400000, len(data)) + data
        for byte in data:
            checksum ^= byte
    body += b"\0" * (15 - len(body) % 16) + bytes([checksum])
    return body + hashlib.sha256(body).digest()


CHANGELOG = "v4.113\n- something\n\nv4.112\n- added can filter\n\nv4.101a\n- x\n"


class TestVersions(unittest.TestCase):
    def test_order(self):
        order = ["4.001g", "4.100", "4.100j", "4.101", "4.101a", "4.110", "4.112", "5.0"]
        self.assertEqual(sorted(order, key=fw.version_key), order)

    def test_what_is_not_a_version_is_refused(self):
        for text in ("", "4", "v4.112 beta", "4.112.1"):
            with self.assertRaises(fw.FirmwareError):
                fw.version_key(text)

    def test_changes_since(self):
        self.assertEqual(fw.changes_since(CHANGELOG, "4.112"), "v4.113\n- something")


class TestRelease(unittest.TestCase):
    FILES = {"changelog.txt": "c", "MFD15_v4.113.flash": "f",
             "MFD15_v4.113_firmware.bin": "a", "MFD15_v4.113_oDSS.bin": "b"}

    def test_the_newest_with_both_files(self):
        rel = fw.release(self.FILES, CHANGELOG)
        self.assertEqual((rel.version, rel.firmware, rel.filesystem),
                         ("4.113", ("MFD15_v4.113_firmware.bin", "a"), ("MFD15_v4.113_oDSS.bin", "b")))

    def test_files_of_another_version_than_the_changelog_s_are_refused(self):
        with self.assertRaises(fw.FirmwareError):
            fw.release(self.FILES, "v4.114\n- y\n" + CHANGELOG)

    def test_a_missing_file_is_refused(self):
        files = dict(self.FILES)
        del files["MFD15_v4.113_oDSS.bin"]
        with self.assertRaises(fw.FirmwareError):
            fw.release(files, CHANGELOG)

    def test_two_firmware_files_of_one_version_are_refused(self):
        with self.assertRaises(fw.FirmwareError):
            fw.release(dict(self.FILES, **{"MFD15_v4.113_device.bin": "d"}), CHANGELOG)

    def test_a_changelog_out_of_order_is_refused(self):
        with self.assertRaises(fw.FirmwareError):
            fw.release(self.FILES, "v4.112\n- a\n\nv4.113\n- b\n")

    def test_the_listing_is_read(self):
        page = ('<div class="flip-entry" id="entry-a"><a href="https://drive.google.com/file/d/'
                'AbC-1_x/view?usp=drive_web"><div class="flip-entry-title">MFD15_v4.113_oDSS.bin'
                '</div></a></div>')
        self.assertEqual(fw.listing(page), {"MFD15_v4.113_oDSS.bin": "AbC-1_x"})

    def test_only_the_firmware_section_s_folder_counts(self):
        page = ('<h2 class="x">Firmware</h2><a href="https://drive.google.com/drive/folders/'
                'FW?usp=sharing">Google-Share</a><h2>Hintergrundbilder</h2>'
                '<a href="https://drive.google.com/drive/folders/PICS">x</a>')
        self.assertEqual(fw.folder_on_page(page), ["FW"])


class TestFiles(unittest.TestCase):
    def test_a_sound_image_passes(self):
        fw.check_firmware(image(), "4.113")

    def test_another_version_is_refused(self):
        with self.assertRaises(fw.FirmwareError):
            fw.check_firmware(image(), "4.114")
        with self.assertRaises(fw.FirmwareError):
            fw.check_firmware(image("4.1130"), "4.113")

    def test_a_flipped_byte_is_refused(self):
        data = bytearray(image())
        data[1000] ^= 1
        with self.assertRaises(fw.FirmwareError):
            fw.check_firmware(bytes(data), "4.113")

    def test_a_cut_image_is_refused(self):
        with self.assertRaises(fw.FirmwareError):
            fw.check_firmware(image()[:-100], "4.113")

    def test_a_web_page_is_refused(self):
        page = b"<!DOCTYPE html><html>Google Drive - virus scan warning" + b" " * 70000
        with self.assertRaises(fw.FirmwareError):
            fw.check_firmware(page, "4.113")
        with self.assertRaises(fw.FirmwareError):
            fw.check_filesystem(page[:4096], 4096)

    def test_the_file_system_must_be_the_partition_s_size(self):
        data = b"\0" * 100 + b"/index.html" + b"\0" * 3985
        fw.check_filesystem(data, 4096)
        with self.assertRaises(fw.FirmwareError):
            fw.check_filesystem(data + b"\0" * 4096, 4096)
        with self.assertRaises(fw.FirmwareError):
            fw.check_filesystem(data.replace(b"index", b"indey"), 4096)

    def test_the_file_system_s_tri_files(self):
        data = b"\0/S-MS3.TRI\0junk/O-OBD29.TRI\x01/index.html/S-MS3.TRI\0/TOOLONGNAME.TRI"
        self.assertEqual(fw.filesystem_tris(data), ["O-OBD29.TRI", "S-MS3.TRI"])


class TestRecord(unittest.TestCase):
    def test_the_record_is_complete(self):
        record = fw.load_record()
        fw.version_key(record["firmware"])
        self.assertGreater(record["fs_size"], 0)
        for key in ("firmware_sha256", "fs_sha256"):
            self.assertRegex(record[key], r"^[0-9a-f]{64}$")


if __name__ == "__main__":
    unittest.main()
