# oDSS by script, from the laptop

*The next step after converter firmware 4.0 is flashed and driven*
(canfuel's `docs/firmware/install.md`, step 2.2, keeps the plan).

**Planned by the owner on 19/12/2026, not yet done**: the next step once the
ECU's `-tel3` image, the converter's 4.0 and its TRI are in the car and a
checking drive has read them. The aim is a script in `tools/` that
does in oDSS what is clicked by hand today — the TRI upload, the eight pages
(`docs/pages.md`), the gear ratios (`docs/sensors.md`,
*GearCalc*) and the re-upload after a page change — written by a Claude Code
session **on the Windows laptop**, which has to see the display's hotspot and
the internet at the same time. A cloud session sees only the internet, and
the phone sees the display but runs nothing. This section is written so that
a session on the laptop can set the laptop up itself; the lines marked
**(you)** are the ones only a person can do.

**Never while the ECU is being written or a capture is running.** oDSS puts
a burst of errors on the CAN bus (`CLAUDE.md`, *Operating oDSS puts errors
on the CAN bus*); the display's hotspot stays off
during both, and the converter is power-cycled afterwards.

**1. The internet over the cable, the Wi-Fi for the display.** The laptop has
one Wi-Fi adapter, and it goes to the display's network `MFD15` (password
`12345678`, `http://192.168.4.1`), which has no internet. The internet comes
from the iPhone by USB:

- Windows needs Apple's *Apple Mobile Device Support* driver, which comes with
  the **Apple Devices** app (Microsoft Store) or iTunes. The session installs
  it: `winget search "Apple Devices" --source msstore`, then `winget install`
  with the id it lists.
- **(you)** On the iPhone, *Settings → Personal Hotspot → Allow Others to
  Join*; plug the cable in; answer *Trust This Computer*.
- A new adapter appears, usually *Apple Mobile Device Ethernet*
  (`Get-NetAdapter`). If the cable will not do, Bluetooth (pair, then
  *Devices and Printers* → the iPhone → *Connect using → Access point*) or a
  second, USB Wi-Fi adapter on the iPhone's hotspot does the same job.

**2. The display's Wi-Fi.** **(you)** The display's hotspot on: both buttons
held until the QR code appears. The session joins it from the command line —
a profile with the network's name and password (`netsh wlan add profile
filename=…`), then `netsh wlan connect name=MFD15` — and unticks *Connect
automatically* on every other known Wi-Fi, so that Windows does not leave a
network that has no internet for one that has.

**3. Which way what goes.** Windows keeps a routing table as Linux does
(`route print`). The display's network must carry `192.168.4.0/24` and
nothing else, the cable everything else. In PowerShell as administrator
(**(you)** confirm the elevation):

```
Get-NetIPInterface -AddressFamily IPv4                     # the adapters' names
Set-NetIPInterface -InterfaceAlias "Wi-Fi" -InterfaceMetric 500
Set-NetIPInterface -InterfaceAlias "<the iPhone's adapter>" -InterfaceMetric 10
route print -4                                             # 0.0.0.0 via 192.168.4.1 left?
route delete 0.0.0.0 mask 0.0.0.0 192.168.4.1             # only if it is
```

Lower metric wins. The route into `192.168.4.0/24` is Windows' own and stays.
Windows will call the display's Wi-Fi "No internet" and keep it.

**4. The check.** `ping 192.168.4.1` answers, `curl -I http://192.168.4.1`
returns oDSS's page, and `curl -I https://github.com` answers too — all three
at once, or the session goes no further.

**5. The tools.** Python with `pip install playwright`; the browser comes with
`python -m playwright install chromium` (it needs the internet, so after step
4). The session then opens oDSS in Playwright, reads the page's structure and
writes the script.

**What goes into git and what does not**: the script, its tests and its
instructions go into this repository (`tools/`, by its rules). **oDSS's own pages,
their HTML and scripts, never** — they are CANchecked's, and the repository is
public; what the session saves of them to learn the page stays in a temporary
directory and is deleted after. The script is checked the way a hand upload
is (`CLAUDE.md`, *Checking after upload*: DisplayVolt 12–14 V, RPM
live), and uploads the TRI once more after it changes the pages.
