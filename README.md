# METEOR-X

Windows 64-bit receiver for Meteor-M LRPT weather satellite imagery.

## Current clean build

- [Windows installer](https://github.com/fubarzi/Meteor-x/releases/download/v2027/METEOR-X-2027-build-2026.12.28.4-Clean-Setup-win64.exe)
- [Portable ZIP](https://github.com/fubarzi/Meteor-x/releases/download/v2027/METEOR-X-2027-build-2026.12.28.4-Clean-Portable-win64.zip)
- [Full source ZIP](https://github.com/fubarzi/Meteor-x/releases/download/v2027/METEOR-X-2027-build-2026.12.28.4-Clean-Source.zip)
- [Release notes](https://github.com/fubarzi/Meteor-x/releases/tag/v2027)

Version 2027, build 2026.12.28.4. New installations start on the 2050 Command Deck. The installer preserves an existing `meteorx.ini`; the portable ZIP uses separate settings. These public packages use generic station settings and contain no personal station details, receiver profiles, recordings, images, logs, or cache.

## Weather temperature

To show a nearby measured temperature, set `[weather] bom_observation` in `meteorx.ini` to a Bureau of Meteorology observation feed code. The weather header then shows the station name and local observation time. It refreshes every 10 minutes and labels the Open-Meteo estimate when the station observation is unavailable or stale. The condition and wind continue to use Open-Meteo.

## 2050 workspace

Drag the divider under **Received Image** downward to make **RF Spectrum** a small titled strip and enlarge the image. Drag it upward to restore the spectrum and waterfall. The size is remembered after restart.

## Reception indicators

The orbital globe is blue when tracked satellites are below your local horizon, red during an overhead pass without incoming image packets, and bright green while image packets arrive. It returns to blue after the pass. The RF spectrum and waterfall are aligned. The Signal indicator requires a candidate LRPT carrier during a local pass; a visible RF peak alone does not mean the decoder has locked.

The example tuner centre is 137.500 MHz, keeping a 137.900 MHz downlink away from the receiver's centre spike. Decoder thresholds are unchanged in this release.

## Raw IQ recording

Enable **Save raw IQ for replay** before a pass. METEOR-X saves a SigMF `.sigmf-data` file with its `.sigmf-meta` companion. Choose **Data → Replay raw IQ…** to run it through the LRPT decoder again. The legacy `.s` importer has been removed.

Set your station coordinates in `meteorx.ini` before using automatic pass scheduling. See the tutorial in the source ZIP for setup details. The full current source is the attached **Full source ZIP** release asset; GitHub's automatic source archive contains only this repository's landing page and licensing documents.

## SHA-256

- Installer: `5B78693C70535F9E3CDA2441A69DB453809E1181DE5E8349AA8AAA2E31BD9870`
- Portable ZIP: `8B82724BCF9899E969060BBEE71907EB86C8DBC2A7564CB7578733AA99BCCECF`
- Source ZIP: `33DE3A9E9A21D31A00C36A6EE76A432D73419B947513E41762E0393E3F1D072D`

See [LICENSE](LICENSE) and [third-party notices](THIRD_PARTY_NOTICES.md).
