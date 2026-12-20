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
  let through for that one request. A firmware update, a licence and CAN
  frames are blocked.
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
