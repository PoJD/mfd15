#!/usr/bin/env python3
"""Does in the display's oDSS what is otherwise clicked by hand.

    python tools/odss.py tri      upload the TRI (only its definitions changed)
    python tools/odss.py pages    set the pages, gears and pop-up, then upload the TRI
    python tools/odss.py all      upload the TRI, set the pages, upload it again
    python tools/odss.py check    read only: compare the display with this repo

The TRI is tri/S-AQY.TRI, the pages and the gear ratios are tri/pages.json.
docs/odss-script.md says how the laptop is set up and why there are three
procedures. The display restarts after every TRI upload with its Wi-Fi off:
the script then asks for both of its buttons to be held, and joins again.

What may be written is let through one request at a time: "Export to display"
and "Upload File". Everything else the page could send -- a firmware update, a
licence, CAN frames -- is blocked for good.

Needs Windows (netsh) and `pip install playwright` with
`python -m playwright install chromium`.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
import time
import urllib.request
from contextlib import contextmanager
from pathlib import Path
from urllib.parse import parse_qsl, urlparse

import validate_tri

REPO = Path(__file__).resolve().parent.parent
TRI = REPO / "tri" / "S-AQY.TRI"
PAGES = REPO / "tri" / "pages.json"
BACKUPS = Path.home() / ".mfd15"

SSID = "MFD15"
PASSWORD = "12345678"  # the display's own default, printed in its manual
URL = "http://192.168.4.1"

# oDSS's own numbers: the views, and the names of the form's fields.
VIEWS = {"six": 4}
TILES = {"six": 6}
PAGE_COUNT = 8
GEAR_FIELD = 160  # Gear1; Gear8 is 167
POPUP_FIELD = 12  # how long a warning pops up, 0 to 3 s; 0 is off

# The only requests that reach the display without write() opening them.
READS = {"/", "/config"}
LIBRARIES = ("/js/", "/flot/")  # fetched once a run
PICTURES = "/pic/"  # never fetched: some thirty requests a load, on a slow display

SLOW = 180_000  # ms; the display renders slowly
LOAD_WAIT = 45_000  # ms; then the page is asked for again
JOIN_MINUTES = 20
EXPORT_WAIT = 45_000  # ms; "Saved!" usually comes within 5 s
EXPORT_TRIES = 2


class OdssError(Exception):
    """The display or its page is not as expected; nothing more is done."""


def say(text: str) -> None:
    print(f"{time.strftime('%H:%M:%S')}  {text}", flush=True)


# --- what is wanted -------------------------------------------------------

def tri_names(path: Path = TRI) -> list[str]:
    lines = path.read_text(encoding="utf-8-sig").splitlines()[1:]
    return [line.split(";")[validate_tri.COL_NAME] for line in lines if line.strip()]


def check_layout(layout: dict, names: list[str]) -> list[str]:
    """Everything wrong with pages.json against the TRI's sensors."""
    errors = []
    if len(layout["pages"]) != PAGE_COUNT:
        errors.append(f"{len(layout['pages'])} pages, the display has {PAGE_COUNT}")
    for number, page in enumerate(layout["pages"], 1):
        if page["view"] not in VIEWS:
            errors.append(f"page {number}: unknown view {page['view']}")
        elif len(page["tiles"]) != TILES[page["view"]]:
            errors.append(f"page {number}: {len(page['tiles'])} tiles")
        errors += [f"page {number}: {tile} is not in the TRI"
                   for tile in page["tiles"] if tile not in names]
        for key in ("max", "highlight"):
            errors += [f"page {number}: {key} names {tile}, not on the page"
                       for tile in page[key] if tile not in page["tiles"]]
    if len(layout["gears"]) != 8 or not all(0 <= g <= 255 for g in layout["gears"]):
        errors.append("gears: eight ratios of 0 to 255 are needed")
    if layout["popup_seconds"] not in range(4):
        errors.append("popup_seconds: the display offers 0 to 3")
    return errors


def differences(layout: dict, state: dict) -> list[str]:
    """What the display holds otherwise than the layout."""
    out = []
    for number, (want, have) in enumerate(zip(layout["pages"], state["pages"]), 1):
        if have["view"] != VIEWS[want["view"]]:
            out.append(f"page {number}: view {have['view']}, wanted {want['view']}")
            continue
        for slot, tile in enumerate(want["tiles"]):
            got = have["tiles"][slot]
            if got["name"] != tile:
                out.append(f"page {number} tile {slot + 1}: {got['name']}, wanted {tile}")
            for key in ("max", "highlight"):
                if got[key] != (tile in want[key]):
                    out.append(f"page {number} {tile}: {key} is {got[key]}")
    for number, (want, have) in enumerate(zip(layout["gears"], state["gears"]), 1):
        if str(want) != have:
            out.append(f"Gear{number}: {have}, wanted {want}")
    if state["popup"] != str(layout["popup_seconds"]):
        out.append(f"Popup: {state['popup']} s, wanted {layout['popup_seconds']}")
    return out


# --- the display's Wi-Fi --------------------------------------------------

class Wifi:
    def __init__(self, url: str, managed: bool = True):
        self.url, self.managed = url, managed

    @staticmethod
    def _netsh(*args: str) -> subprocess.CompletedProcess:
        return subprocess.run(["netsh", "wlan", *args], capture_output=True,
                              text=True, errors="replace")

    def answers(self) -> bool:
        """oDSS itself answers, and over the display's own network."""
        if self.managed:
            shown = self._netsh("show", "interfaces").stdout
            if not re.search(rf"(?m)^\s+SSID\s+:\s+{SSID}\s*$", shown):
                return False
        try:
            with urllib.request.urlopen(self.url + "/", timeout=15) as reply:
                return b"submitconfig" in reply.read()
        except OSError:
            return False

    def _add_profile(self) -> None:
        if self._netsh("show", "profile", f"name={SSID}").returncode == 0:
            return
        xml = f"""<?xml version="1.0"?>
<WLANProfile xmlns="http://www.microsoft.com/networking/WLAN/profile/v1">
<name>{SSID}</name><SSIDConfig><SSID><name>{SSID}</name></SSID></SSIDConfig>
<connectionType>ESS</connectionType><connectionMode>manual</connectionMode>
<MSM><security><authEncryption><authentication>WPA2PSK</authentication>
<encryption>AES</encryption><useOneX>false</useOneX></authEncryption>
<sharedKey><keyType>passPhrase</keyType><protected>false</protected>
<keyMaterial>{PASSWORD}</keyMaterial></sharedKey></security></MSM></WLANProfile>"""
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "profile.xml"
            path.write_text(xml, encoding="ascii")
            self._netsh("add", "profile", f"filename={path}", "user=current")

    def join(self) -> None:
        if self.answers():
            return
        say(f">>> HOLD BOTH BUTTONS of the display until the QR code shows "
            f"(waiting up to {JOIN_MINUTES} min)")
        if self.managed:
            self._add_profile()
        deadline = time.monotonic() + JOIN_MINUTES * 60
        while time.monotonic() < deadline:
            # One attempt is left to finish: a second request cancels the first.
            if self.managed:
                self._netsh("connect", f"name={SSID}")
            attempt = time.monotonic() + 25
            while time.monotonic() < attempt:
                time.sleep(1)
                if self.answers():
                    say("connected to the display")
                    return
                if self.managed and re.search(r"(?m)^\s+State\s+:\s+disconnected",
                                              self._netsh("show", "interfaces").stdout):
                    break
        raise OdssError("the display's Wi-Fi did not appear")

    def wait_gone(self) -> None:
        """After an upload the display restarts; the old connection must end."""
        deadline = time.monotonic() + 180
        while time.monotonic() < deadline:
            if not self.answers():
                return
            time.sleep(2)
        raise OdssError("the display did not restart after the upload")


# --- oDSS -----------------------------------------------------------------

READ_STATE = """() => ({
  sensors: document.querySelector('.sensors').textContent.split(';').slice(0, -1),
  firmware: [...document.querySelectorAll('#formcfg tr')]
    .filter(r => r.cells[0] && r.cells[0].textContent.trim() == 'Firmware')
    .map(r => r.cells[1].textContent.trim())[0],
  trifile: document.querySelector('#formcfg [name=trifile]').value,
  popup: document.querySelector('#formcfg [name="%d"]').value,
  pages: [...document.querySelectorAll('#formcfg input.pageselect')].map(p => {
    const box = p.parentElement, bits = c => +box.querySelector('input[type=hidden].' + c).value;
    return {view: +p.value, tiles: [...box.querySelectorAll('select.sensorselect')].map((s, i) => ({
      name: s.selectedOptions[0] ? s.selectedOptions[0].text : '',
      max: !!(bits('option2') >> i & 1), highlight: !!(bits('option1') >> i & 1)}))};
  }),
  gears: [...Array(8).keys()].map(i =>
    document.querySelector(`#formcfg [name="${%d + i}"]`).value),
})""" % (POPUP_FIELD, GEAR_FIELD)


class Odss:
    def __init__(self, page, url: str):
        self.page, self.url, self._open = page, url, None
        self._libraries = {}
        page.set_default_timeout(SLOW)
        page.route("**/*", self._guard)

    def _guard(self, route) -> None:
        request = route.request
        path = urlparse(request.url).path
        get = request.method == "GET"
        if get and path.startswith(PICTURES):
            route.fulfill(status=200, content_type="image/png", body=b"")
        elif get and path.startswith(LIBRARIES):
            if path not in self._libraries:
                self._libraries[path] = route.fetch(timeout=LOAD_WAIT).body()
            route.fulfill(status=200, content_type="text/javascript",
                          body=self._libraries[path])
        elif (get and path in READS) or (request.method == "POST" and path == self._open):
            route.continue_()
        else:
            say(f"blocked: {request.method} {path}")
            route.abort()

    @contextmanager
    def _write(self, path: str, timeout: int = SLOW):
        self._open = path
        try:
            with self.page.expect_response(lambda r: urlparse(r.url).path == path,
                                           timeout=timeout) as reply:
                yield
            if not reply.value.ok:
                raise OdssError(f"{path} answered {reply.value.status}")
        finally:
            self._open = None

    def load(self) -> dict:
        """The page fresh from the display, with its configuration open."""
        self.page.goto(self.url + "/", wait_until="load", timeout=LOAD_WAIT)
        # oDSS hides its "Loading page" cover on the window's load event, which can
        # come before its script listens for it; the cover then blocks every click.
        self.page.evaluate("new Promise(done => $(() => { $('#fulloverlay').hide(); done(); }))")
        self.page.locator("div.configmain > i").click(timeout=LOAD_WAIT)
        self.page.wait_for_function(
            f"document.querySelectorAll('#formcfg .viewselecter').length == {PAGE_COUNT}"
            " && document.querySelector('.wait.hidden')", timeout=LOAD_WAIT)
        return self.page.evaluate(READ_STATE)

    def form(self) -> dict:
        return dict(parse_qsl(self.page.evaluate("$('#formcfg').serialize()"),
                              keep_blank_values=True))

    def backup(self) -> Path:
        """In the format of oDSS's own "Save to file"; "Load from file" reads it."""
        BACKUPS.mkdir(exist_ok=True)
        path = BACKUPS / time.strftime("mfd15-config-%Y%m%d-%H%M%S.cfg")
        path.write_text(self.page.evaluate("$('#formcfg').serialize()"), encoding="ascii")
        return path

    def _section(self, title: str) -> None:
        self.page.locator(".clickh2", has_text=f"[{title}]").click()

    def set_layout(self, layout: dict) -> None:
        page = self.page
        self._section("Pages")
        for number, want in enumerate(layout["pages"]):
            box = page.locator("#formcfg td.tdpageselect").nth(number)
            view = VIEWS[want["view"]]
            if box.locator("input.pageselect").input_value() != str(view):
                box.locator(".viewselecter").click()
                page.locator(f"#pageselecter .view{view}.viewselect").click()
            for slot, tile in enumerate(want["tiles"]):
                box.locator("select.sensorselect").nth(slot).select_option(label=tile)
                for key, option in (("max", "option2"), ("highlight", "option1")):
                    switch = box.locator(f"input[type=checkbox].{option}.shift{slot}")
                    if switch.is_checked() != (tile in want[key]):
                        switch.locator("xpath=..").click()
        self._section("Gears")
        for number, ratio in enumerate(layout["gears"]):
            page.locator(f'#formcfg [name="{GEAR_FIELD + number}"]').fill(str(ratio))
        self._section("General settings")
        page.locator(f'#formcfg [name="{POPUP_FIELD}"]').select_option(str(layout["popup_seconds"]))

    def export(self) -> None:
        with self._write("/submit", EXPORT_WAIT):
            self.page.locator("#submitconfig").click()
        self.page.wait_for_function(
            "['Saved!', 'Export to display'].includes(document.querySelector('#submitconfig').value)")

    def upload(self, path: Path) -> None:
        if not self.page.locator("#file-upload2").count():
            raise OdssError("no Upload File on the page")
        self.page.locator("div.upload > i").click()
        with self._write("/upload"):
            self.page.locator("#file-upload2").set_input_files(str(path))
        self.page.wait_for_function(
            "document.querySelector('#infofield').textContent.includes('upload complete')")


# --- the procedures -------------------------------------------------------

class Run:
    def __init__(self, odss: Odss, wifi: Wifi, layout: dict):
        self.odss, self.wifi, self.layout = odss, wifi, layout
        self.names = tri_names()

    def load(self) -> dict:
        self.wifi.join()
        for attempt in range(3):
            try:
                return self.odss.load()
            except Exception as error:  # the display drops a request now and then
                if attempt == 2:
                    raise OdssError(f"oDSS does not load: {error}") from error
                say("oDSS did not load, once more")
                time.sleep(3)

    def sensors_are_ours(self, state: dict) -> None:
        if state["trifile"] != TRI.name:
            raise OdssError(f"the active TRI is {state['trifile']}, not {TRI.name}")
        if state["sensors"] != self.names:
            raise OdssError("the display's sensors are not this TRI's")

    def upload(self) -> None:
        say(f"uploading {TRI.name}")
        self.odss.upload(TRI)
        say("uploaded; the display restarts -- do not switch it off")
        self.wifi.wait_gone()

    def set_pages(self, state: dict) -> None:
        """Set, export and read back. No restart may come before the upload.

        The display has dropped its Wi-Fi in the middle of an export and kept
        nothing of it (20/12/2026), so what counts is what is read back.
        """
        for attempt in range(1, EXPORT_TRIES + 1):
            self.sensors_are_ours(state)
            before = self.odss.form()
            say("setting the pages and gears")
            self.odss.set_layout(self.layout)
            wanted = self.odss.form()
            wrong = differences(self.layout, self.odss.page.evaluate(READ_STATE))
            if wrong:
                raise OdssError("the form did not take: " + "; ".join(wrong))
            say(f"{sum(before.get(k) != v for k, v in wanted.items())} fields change; exporting")
            try:
                self.odss.export()
                say("exported")
            except Exception as error:
                say(f"the export was not answered ({str(error).splitlines()[0]})")
            state = self.load()
            kept = self.odss.form()
            lost = [k for k, v in wanted.items() if kept.get(k) != v]
            if not lost:
                say("read back from the display: kept")
                return
            say(f"try {attempt} of {EXPORT_TRIES}: {len(lost)} fields were not kept")
        raise OdssError("the display does not keep the pages")

    def check(self, pages: bool) -> bool:
        state = self.load()
        self.sensors_are_ours(state)
        say(f"{len(self.names)} sensors as in {TRI.name}, display firmware {state['firmware']}")
        wrong = differences(self.layout, state) if pages else []
        for line in wrong:
            say(line)
        if pages and not wrong:
            say("pages, gears and pop-up as in pages.json")
        return not wrong

    def procedure(self, name: str) -> bool:
        if name != "check":
            state = self.load()
            say(f"settings saved to {self.odss.backup()}")
            if name in ("tri", "all"):
                self.upload()
            if name == "all":
                state = self.load()
            if name in ("pages", "all"):
                self.set_pages(state)
                self.upload()
        ok = self.check(pages=name != "tri")
        if name != "check":
            say("now look at page 1: CLT and OilTemp live, EcuVolt near the battery's voltage; "
                "then switch the ignition off and on (the converter's Unhealthy)")
        return ok


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Upload the TRI and set the pages in oDSS.")
    ap.add_argument("procedure", choices=["tri", "pages", "all", "check"])
    ap.add_argument("--url", default=URL, help=argparse.SUPPRESS)  # a stand-in, for a trial
    args = ap.parse_args(argv)

    layout = json.loads(PAGES.read_text(encoding="utf-8"))
    errors = validate_tri.check(TRI) + check_layout(layout, tri_names())
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1

    from playwright.sync_api import Error, sync_playwright
    wifi = Wifi(args.url, managed=args.url == URL)
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(viewport={"width": 1100, "height": 1400})
            ok = Run(Odss(page, args.url), wifi, layout).procedure(args.procedure)
            browser.close()
    except (OdssError, Error) as error:
        say(f"STOPPED: {error}")
        return 1
    say("done" if ok else "done, with the differences above")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
