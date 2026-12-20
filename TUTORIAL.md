# METEOR-X Overdrive: Windows setup and first reception

This guide covers METEOR-X Overdrive 4.0.21, build 2026.12.20.7, for Windows 64-bit. It receives and decodes Meteor-M LRPT imagery with a supported SDR. The installer bundles the RTL-SDR Blog V3/V4, Airspy Mini / R2, and HackRF One host libraries.

## 1. Download and install

- **Installer:** Download the `Setup-win64.exe` asset from the release and run it. An existing `meteorx.ini` is preserved during an upgrade.
- **Portable:** Download the `Portable-win64.zip` asset, extract the **whole** `Meteor-X Overdrive` folder to a writable location, and run `METEOR-X.exe` there. Keep the `drivers` folder beside the EXE.

If Windows has no WinUSB driver for your RTL-SDR, open **Drivers > Install the WinUSB USB driver** in METEOR-X and use Zadig for the correct RTL-SDR device. Do not replace a driver for another device. The app includes the RTL-SDR Blog DLL; **Drivers > RTL-SDR driver diagnostics** shows which DLL it loaded.

## 2. Set your station

Close METEOR-X, then edit `meteorx.ini` beside the EXE. Under `[station]`, replace the placeholder `latitude`, `longitude`, `altitude_m`, and `callsign` values with your own. Latitude and longitude are decimal degrees; altitude is metres. Leave `town` blank to show the nearest town from those coordinates, or enter a town name to override it. Save the file and reopen the app. The globe in the empty Received image panel centres on these coordinates and marks your station; its label uses `town` when set, otherwise the nearest town or your callsign.

If the install folder is read-only, METEOR-X uses `%LOCALAPPDATA%\MeteorRX\meteorx.ini` instead. Hover over the status bar to see which INI is active, then edit that file.

The supplied settings contain `latitude = 0`, `longitude = 0`, and `callsign = GROUND STATION` only as examples. The default image output folder is `Documents\MeteorRX`.

## 3. Connect and configure the receiver

Connect the antenna and SDR, then use **Detect** in METEOR-X to select the receiver. Choose a suitable gain for your antenna setup. The package defaults to automatic RTL gain and **Bias-T off**. Enable Bias-T only if your connected preamp needs power from the SDR and is rated for it. Your saved receiver settings may differ from the package defaults.

For **Airspy Mini**, connect it, press **Detect**, and select the Airspy profile. The supplied 3 MS/s rate and sensitivity gain 10 are starting points. For **HackRF One**, install its WinUSB USB driver if Windows has not already done so, then press **Detect** and select the HackRF profile. The bundled library runs it at 2.4 MS/s by default.

The included example tuner centre is 137.900 MHz. Check the active satellite and frequency before a pass; frequencies and operating modes can change. Keep TLE data current so the pass predictions are useful.

## 4. Receive a pass

Select a predicted Meteor-M pass and press **Start**. The signal indicator shows received energy, but decoding begins only when the Viterbi and frame indicators lock. A strong signal alone does not guarantee a picture. If the signal is strong but those indicators stay dark, check the antenna and preamp connections, receiver selection, gain, Bias-T, and frequency.

Automatic scheduling is **off** in the supplied settings. Enable it in the app's configuration when you want unattended passes, and leave the app and receiver running. After a pass, look in the output folder for saved images and `.cadu` data.

## 5. Edit and save images

For a night pass containing channels 1, 2, and 4, choose **Night IR (Channel 4)** from the Received image **View** dropdown. This displays the infrared channel alone. The visible channels 1 and 2 may appear dark at night. A pass with only channels 1, 2, and 3 cannot produce the Night IR view because it has no channel 4 data.

Use **Edit > Crop** to select part of the image currently shown in the Received image panel. The cropped result appears in that panel and is saved with the pass-information watermark at the bottom when the watermark option is enabled in Enhancements.

In **Enhancements**, set **Composite city size** from **1** (smallest) to **10** for readable city names on composite imagery. The city text uses a clear font without black backgrounds.

Existing `meteorrx.ini` settings are copied to `meteorx.ini` when the app first finds the old file. The old file is kept for backup.

## Image repair in this build

Build 2026.12.10.1 adds a second repair pass for overlapping gaps in the two visible image channels. It can reduce a broad black band caused by missing packets. Repaired pixels are estimates and can show streaking; the original `.cadu` capture remains the source for exact reprocessing. This repair cannot restore data that was never received.

## Checksums

The release notes list SHA-256 checksums for the installer, portable ZIP, and source ZIP. In PowerShell, run `Get-FileHash -Algorithm SHA256 .\<downloaded-file>` and compare the result before installing.

See the package's `LICENSE`, `THIRD_PARTY_NOTICES.md`, and driver `SOURCE.txt` files for licensing and attribution.

