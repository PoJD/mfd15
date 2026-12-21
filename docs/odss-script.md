# oDSS by script, from the laptop

`tools/odss.py` does in oDSS what is otherwise clicked by hand: the TRI
upload, the eight pages and the gear ratios. First used on 20/12/2026, for
firmware 4.0's file and pages (display firmware 4.112).

```
python tools/odss.py tri      # only the TRI's definitions changed
python tools/odss.py pages    # only the pages or gears changed
python tools/odss.py all      # both
python tools/odss.py check    # read only: the display against this repository
```

The TRI is `tri/S-AQY.TRI`, the pages and gears are `tri/pages.json`
(`docs/pages.md` says what they are for; change the two together).
`--pages FILE` takes the layout from another file — an earlier one out of
git, say (`git show 55d3637:tri/pages.json`, firmware 4.0's) — for `pages`,
`all` and `check` alike; without it the owner's pages are the ones set.

**Never while the ECU is being written or a capture is running.** oDSS puts
a burst of errors on the CAN bus (`CLAUDE.md`, *Operating oDSS puts errors
on the CAN bus*). Switch the ignition off and on afterwards: the converter's
`UNHEALTHY` stays on until then.

## What the person does

1. The iPhone on the cable, its *Personal Hotspot* **on**, the ignition on.
2. **Hold both of the display's buttons until the QR code shows, each time
   the script asks**: at the start and after every TRI upload, because the
   display then restarts with its Wi-Fi off. The script joins by itself.
3. Look at page 1 at the end: CLT and OilTemp live, EcuVolt near the
   battery's voltage (RPM and DisplayVolt are on no page).

## The three procedures (the owner, 20/12/2026)

| What changes | Steps |
|---|---|
| the TRI's definitions only | upload the TRI |
| the pages only | set the pages, export, then upload the TRI, **with no restart of the display in between**: without the upload the pages fall apart |
| both | upload the TRI (the new sensors are not on offer before), set the pages, export, upload the TRI again |

## What the script makes sure of

- **It writes two things only**, *Export to display* and *Upload File*, each
  let through for that one request. A licence and CAN frames are blocked;
  the display's firmware goes only by `update --install` (below).
- The settings are saved first, to `.mfd15` in the user's folder, in the
  format of oDSS's *Save to file*; *Load from file* reads them.
- Pages are set only when the display's sensors are this TRI's, and what
  counts is what is read back after the export.
- oDSS's pictures are not fetched: some thirty requests at every load, on a
  slow display.
- oDSS's "Loading page" cover is hidden by the script: twice it stayed up at
  a second load, as far as is known, and held a click for three minutes.

**The first export made the display restart, and nothing of it was kept**
(20/12/2026, some 25 s after the laptop joined following a TRI upload). The
same export six minutes later was answered within 4 s and kept. The cause is
not established. The script reads back, and exports once more if it must.

**A TRI upload can be cut short by the display's restart** (21/12/2026).
Twice in one session the display restarted before it answered the upload;
the first time the file had taken, the second time it had not: the display
then held **37 sensors**, this file's first 31 and the internal defaults
(AIN1…) from row 32 on. The page showed nothing wrong. So the script:

- takes the display's Wi-Fi going away during an upload as its end, not as
  a failure, watching only the laptop's own connection (`netsh`), so that
  nothing is asked of the display while it writes;
- **reads back after every TRI upload** that the display's sensors are this
  file's 63, in order, and uploads once more if they are not;
- joins the Wi-Fi again before each of five tries to load oDSS, asking for
  the QR code again if it is gone: the display once dropped its Wi-Fi with
  a red error on its screen 50 s after the laptop had joined, and restarted
  of itself (21/12/2026).

`python tools/odss.py check` names the first rows that differ.

## The display's firmware

```
python tools/odss.py version                  # the internet only: anything newer?
python tools/odss.py update                   # a dry run: download, check, back up
python tools/odss.py update --install 4.113   # writes the display's firmware
```

`tri/display.json` holds the firmware the display runs (4.112 on
21/12/2026, read from oDSS's *Device information*), the size of its file
system and the SHA-256 of both files. `check` fails when the display says
another version. CANchecked links a Google Drive folder from its downloads
page; the folder has `changelog.txt`, newest first, and the two files of an
over-the-air update, `MFD15_v<version>_firmware.bin` and `..._oDSS.bin`.
They go to oDSS's *Update device* one after the other (`POST /update`, the
field `update`); the display restarts after each (manual §5.1).

**Firmware 5.x is not for this script, ever.** The downloads page says
4.x to 5.x goes by USB cable only, with CANchecked's DSS, and that 5.x is
set up from a phone app by Bluetooth, **without oDSS and without the
Wi-Fi** — the end of `tools/odss.py` as it stands. `update` refuses any
change of the major version; whether to go to 5.x at all is the owner's.

**Why it is paranoid, and how.** oDSS's own page shows *Update done* when
the update failed as well (its error handler sets the same flag), CANchecked
publishes no checksums, and a TRI upload has already been seen cut short by
the display's restart. So `update`:

- installs only the changelog's newest version, only if it is newer than
  `display.json`'s and of the same major, and only if the folder holds
  exactly one firmware and one file-system file of that version; it stops
  if the downloads page's *Firmware* section links another folder;
- checks the files before anything is sent: the firmware must be a whole
  ESP32 image whose checksum and appended SHA-256 hold and which names the
  version; the file system must be the installed one's size (another size
  is another partition) with `/index.html` in it; a web page in place of a
  file is refused. The files are kept in `~/.mfd15/firmware/<version>`,
  never in git (they are CANchecked's);
- stops before the first write unless `--install` names that version, and
  only after it has loaded oDSS, seen the version `display.json` names (or
  the new one, see below) and saved the settings;
- sends the firmware first, then reads the version back: not the new one,
  and it stops with the file system untouched (the old page still serves
  oDSS for a second try);
- sends the file system, then reads back oDSS's list of TRI files: it must
  be exactly the image's, and `S-AQY.TRI` gone from it, which proves the
  file system was written (its version is nowhere to be read);
- only then writes `display.json` (commit it), asks for a look at the
  display (no *please update fs*, manual FAQ 9.9), uploads the TRI, sets the
  pages, uploads the TRI again, checks, and names every setting that differs
  from the backup taken before (oDSS's *Load from file* takes that file);
- run again after a stop, it sees the new firmware on the display and sends
  only the file system.

Walked end to end on 21/12/2026 against a stand-in display serving oDSS's
saved page and a made-up 4.113: the whole update, a firmware that does not
take, a file system that does not take, and the second run after it. **Not
yet run on the display: CANchecked's newest is 4.112, which it runs.** The
first real update wants the owner at the car and the ignition held on; if
the display is ever left without a working firmware, holding the right
button while switching the ignition on offers a reset and the hotspot
(manual FAQ 9.7), and the USB cable is the last way back (§5.2).

## Setting a laptop up

The Wi-Fi goes to the display, the internet comes from the iPhone by USB.
The script itself needs no internet; a Claude Code session does.

- **The iPhone's adapter**: `winget install --id 9NP83LWLPZ9K --source msstore`
  (*Apple Devices*), plug the phone in, unlock it, *Trust This Computer*. If
  `Get-NetAdapter` shows no *Apple Mobile Device Ethernet*, the drivers are in
  Windows Update, *Optional updates*: first Apple's *USBDevice*, and after it
  Apple's *Net*.
- **Do not switch the iPhone's hotspot off**: the cable uses it too. The
  laptop's Wi-Fi may be on it; the script moves it to `MFD15`.
- **No routes had to be changed**: Windows gave the cable the lower metric
  (35 against 55), so the internet stayed on it.
- `python -m pip install playwright`, `python -m playwright install chromium`.

**oDSS's own pages, their HTML and scripts, never go into git**: they are
CANchecked's, and the repository is public.
