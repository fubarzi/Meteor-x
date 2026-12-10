# METEOR-X Overdrive: Windows setup and first reception

This guide covers METEOR-X Overdrive 4.0.3, build 2026.12.10.6, for Windows 64-bit. It receives and decodes Meteor-M LRPT imagery with a supported SDR. The installer and portable ZIP contain the same app and bundled RTL-SDR Blog V3/V4 driver.

## 1. Download and install

- **Installer:** Download the `Setup-win64.exe` asset from the [latest release](https://github.com/fubarzi/Meteor-x/releases/latest) and run it. An existing `meteorrx.ini` is preserved during an upgrade.
- **Portable:** Download the `Portable-win64.zip` asset, extract the **whole** `Meteor-X Overdrive` folder to a writable location, and run `METEOR-X.exe` there. Keep the `drivers` folder beside the EXE.

If Windows has no WinUSB driver for your RTL-SDR, open **Drivers > Install the WinUSB USB driver** in METEOR-X and use Zadig for the correct RTL-SDR device. Do not replace a driver for another device. The app includes the RTL-SDR Blog DLL; **Drivers > RTL-SDR driver diagnostics** shows which DLL it loaded.

## 2. Set your station

Close METEOR-X, then edit `meteorrx.ini` beside the EXE. Under `[station]`, replace the placeholder `latitude`, `longitude`, `altitude_m`, and `callsign` values with your own. Latitude and longitude are decimal degrees; altitude is metres. Save the file and reopen the app.

The supplied settings contain `latitude = 0`, `longitude = 0`, and `callsign = GROUND STATION` only as examples. The default image output folder is `Documents\MeteorRX`.

## 3. Connect and configure the receiver

Connect the antenna and SDR, then use **Detect** in METEOR-X to select the receiver. Choose a suitable gain for your antenna setup. The package defaults to automatic RTL gain and **Bias-T off**. Enable Bias-T only if your connected preamp needs power from the SDR and is rated for it. Your saved receiver settings may differ from the package defaults.

The included example tuner centre is 137.900 MHz. Check the active satellite and frequency before a pass; frequencies and operating modes can change. Keep TLE data current so the pass predictions are useful.

## 4. Receive a pass

Select a predicted Meteor-M pass and press **Start**. The signal indicator shows received energy, but decoding begins only when the Viterbi and frame indicators lock. A strong signal alone does not guarantee a picture. If the signal is strong but those indicators stay dark, check the antenna and preamp connections, receiver selection, gain, Bias-T, and frequency.

Automatic scheduling is **off** in the supplied settings. Enable it in the app's configuration when you want unattended passes, and leave the app and receiver running. After a pass, look in the output folder for saved images and `.cadu` data.

## 5. Home marker and image enhancements

Enter your station coordinates and callsign in `meteorrx.ini`. When the station falls within a received image or mosaic, METEOR-X draws a cyan dot with the callsign beside it. Open **Enhance...** above the received image and use **Display home location** to show or hide them. **Rotate image 180 degrees** rotates the preview and saved enhanced copy.

City names and the home callsign have clearer text with a dark outline. The callsign uses the city label size. In the mosaic viewer, it follows that viewer's city size control.

## Image repair in this build

Build 2026.12.10.1 added a second repair pass for overlapping gaps in the two visible image channels; it remains included. It can reduce a broad black band caused by missing packets. Repaired pixels are estimates and can show streaking; the original `.cadu` capture remains the source for exact reprocessing. This repair cannot restore data that was never received.

## Checksums

The release notes list SHA-256 checksums for both downloads. In PowerShell, run `Get-FileHash -Algorithm SHA256 .\<downloaded-file>` and compare the result before installing.

See the package's `LICENSE`, `THIRD_PARTY_NOTICES.md`, and driver `SOURCE.txt` files for licensing and attribution.
