# METEOR-X

Windows 64-bit receiver for Meteor-M LRPT weather satellite imagery.

## Current clean build

- [Windows installer](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.22-clean-2026.12.26.14/METEOR-X-4.0.22-build-2026.12.26.14-Clean-Setup-win64.exe)
- [Portable ZIP](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.22-clean-2026.12.26.14/METEOR-X-4.0.22-build-2026.12.26.14-Clean-Portable-win64.zip)
- [Full source ZIP](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.22-clean-2026.12.26.14/METEOR-X-4.0.22-build-2026.12.26.14-Clean-Source.zip)
- [Release notes](https://github.com/fubarzi/Meteor-x/releases/tag/v4.0.22-clean-2026.12.26.14)

Version 4.0.22, build 2026.12.26.14. New installations start on the 2050 Command Deck. The installer preserves an existing `meteorx.ini`; the portable ZIP uses separate settings. These public packages use generic station settings and contain no personal station details, receiver profiles, recordings, images, logs, or cache.

## Weather temperature

To show a nearby measured temperature, set `[weather] bom_observation` in `meteorx.ini` to a Bureau of Meteorology observation feed code. The weather header then shows the station name and local observation time. It refreshes every 10 minutes and labels the Open-Meteo estimate when the station observation is unavailable or stale. The condition and wind continue to use Open-Meteo.

## 2050 workspace

Drag the divider under **Received Image** downward to make **RF Spectrum** a small titled strip and enlarge the image. Drag it upward to restore the spectrum and waterfall. The size is remembered after restart.

## Raw IQ recording

Enable **Save raw IQ for replay** before a pass. METEOR-X saves a SigMF `.sigmf-data` file with its `.sigmf-meta` companion. Choose **Data → Replay raw IQ…** to run it through the LRPT decoder again. The legacy `.s` importer has been removed.

Set your station coordinates in `meteorx.ini` before using automatic pass scheduling. See the tutorial in the source ZIP for setup details. The full current source is the attached **Full source ZIP** release asset; GitHub's automatic source archive contains only this repository's landing page and licensing documents.

## SHA-256

- Installer: `59D2F6C13180D43194B62FFD0895DEF8050E29248A12B057F5C042CC77550F74`
- Portable ZIP: `FB0D3E3F281719BC6392AD4C0DE481654B9A65103A99739DE7F10F5401A3F712`
- Source ZIP: `2818A6CCD13FDA40E35719DDFC908BBBBABAD8C499819A16CA5903DCE661D54E`

See [LICENSE](LICENSE) and [third-party notices](THIRD_PARTY_NOTICES.md).
