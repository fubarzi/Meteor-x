# METEOR-X

Windows 64-bit receiver for Meteor-M LRPT weather satellite imagery.

## Current clean build

Version **2027**, build **2026.12.28.14**.

- [Windows installer](https://github.com/fubarzi/Meteor-x/releases/download/v2027-2026.12.28.14/METEOR-X-2027-build-2026.12.28.14-Clean-Setup-win64.exe)
- [Portable ZIP](https://github.com/fubarzi/Meteor-x/releases/download/v2027-2026.12.28.14/METEOR-X-2027-build-2026.12.28.14-Clean-Portable-win64.zip)
- [Full source ZIP](https://github.com/fubarzi/Meteor-x/releases/download/v2027-2026.12.28.14/METEOR-X-2027-build-2026.12.28.14-Clean-Source.zip)
- [Release notes](https://github.com/fubarzi/Meteor-x/releases/tag/v2027-2026.12.28.14)

New installations start with the Classic green interface and generic station settings. The installer preserves an existing `meteorx.ini`. Public packages exclude personal station details, receiver profiles, recordings, images, logs, and caches.

## Weather and tracking

The weather bar uses recent Bureau of Meteorology sky, temperature, and wind observations when a nearby feed is configured. Missing or stale observations use a labelled Open-Meteo estimate. The world tracker shares the receiver's TLE cache, avoiding duplicate downloads. M2-3 is yellow and M2-4 is blue; range rings change with in-range and packet reception state.

The header shows published LRPT transmitter status and transmitting channels for M2-3 and M2-4. This is a periodically checked published report, not live satellite telemetry.

## Reception and replay

Enable **Save raw IQ for replay** before a pass to save SigMF `.sigmf-data` and `.sigmf-meta` files. **Replay IQ…** runs them through the decoder and follows the recorded pass on the tracker when the file contains its TLE and station metadata. The tracker returns to live view when replay ends. A bundled alert sounds at pass arrival and replay start.

The received image fits its pane automatically. **Precipitation** is a relative, SatDump-inspired cloud colour view, not a rainfall measurement. The example tuner centre is 137.500 MHz so a 137.900 MHz downlink is clear of the tuner DC spike.

Set your station coordinates and callsign in `meteorx.ini` before using automatic pass scheduling. See the tutorial in the Full source ZIP for setup details. GitHub's automatic source archive contains this repository's landing documents; the attached Full source ZIP contains the complete application.

## SHA-256

- Installer: `68C1ACA97EE8356E190422510D591ED507DB12E5B56A2C29502F06261372185E`
- Portable ZIP: `8DD37D7FA2227720734DCE8D425B533B214D8EE025548E7E9C79FCD1075213AD`
- Source ZIP: `882B10E6DD367E2FE0847642F899229378EAD2D87C71251ED642161E318A0278`

See [LICENSE](LICENSE) and [third-party notices](THIRD_PARTY_NOTICES.md).
