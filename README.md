# METEOR-X

Windows 64-bit receiver for Meteor-M LRPT weather satellite imagery.

## Current clean build

- [Windows installer](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.22-clean-2026.12.26.13/METEOR-X-4.0.22-build-2026.12.26.13-Clean-Setup-win64.exe)
- [Portable ZIP](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.22-clean-2026.12.26.13/METEOR-X-4.0.22-build-2026.12.26.13-Clean-Portable-win64.zip)
- [Full source ZIP](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.22-clean-2026.12.26.13/METEOR-X-4.0.22-build-2026.12.26.13-Clean-Source.zip)
- [Release notes](https://github.com/fubarzi/Meteor-x/releases/tag/v4.0.22-clean-2026.12.26.13)

Version 4.0.22, build 2026.12.26.13. New installations start on the 2050 Command Deck. The installer preserves an existing `meteorx.ini`; the portable ZIP uses separate settings. These public packages use generic station settings and contain no personal station details, receiver profiles, recordings, images, logs, or cache.

## 2050 workspace

Drag the divider under **Received Image** downward to make **RF Spectrum** a small titled strip and enlarge the image. Drag it upward to restore the spectrum and waterfall. The size is remembered after restart.

## Raw IQ recording

Enable **Save raw IQ for replay** before a pass. METEOR-X saves a SigMF `.sigmf-data` file with its `.sigmf-meta` companion. Choose **Data → Replay raw IQ…** to run it through the LRPT decoder again. The legacy `.s` importer has been removed.

Set your station coordinates in `meteorx.ini` before using automatic pass scheduling. See the tutorial in the source ZIP for setup details. The full current source is the attached **Full source ZIP** release asset; GitHub's automatic source archive contains only this repository's landing page and licensing documents.

## SHA-256

- Installer: `3027C04034E0090B9FC6D9197D5B872C960D56BF956365F62B076BF484089438`
- Portable ZIP: `94295C0C2F85E8EA26F91A6A55B170E9A937B87BAEE81CD652C4E0F440B0AE68`
- Source ZIP: `B9DAEC09B81378F710C9C31684C15615B0722C49052CBAD067726E0972455A5A`

See [LICENSE](LICENSE) and [third-party notices](THIRD_PARTY_NOTICES.md).
