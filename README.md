# METEOR-X

Windows 64-bit receiver for Meteor-M LRPT weather satellite imagery.

## Current clean build

- [Windows installer](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.22-clean-2026.12.26.12/METEOR-X-4.0.22-build-2026.12.26.12-Clean-Setup-win64.exe)
- [Portable ZIP](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.22-clean-2026.12.26.12/METEOR-X-4.0.22-build-2026.12.26.12-Clean-Portable-win64.zip)
- [Full source ZIP](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.22-clean-2026.12.26.12/METEOR-X-4.0.22-build-2026.12.26.12-Clean-Source.zip)
- [Release notes](https://github.com/fubarzi/Meteor-x/releases/tag/v4.0.22-clean-2026.12.26.12)

Version 4.0.22, build 2026.12.26.12. New installations start on the 2050 Command Deck. The installer preserves an existing `meteorx.ini`; the portable ZIP uses separate settings. These public packages use generic station settings and contain no personal station details, receiver profiles, recordings, images, logs, or cache.

## Raw IQ recording

Enable **Save raw IQ for replay** before a pass. METEOR-X saves a SigMF `.sigmf-data` file with its `.sigmf-meta` companion. Choose **Data → Replay raw IQ…** to run it through the LRPT decoder again. The legacy `.s` importer has been removed.

Set your station coordinates in `meteorx.ini` before using automatic pass scheduling. See the tutorial in the source ZIP for setup details. The full current source is the attached **Full source ZIP** release asset; GitHub's automatic source archive contains only this repository's landing page and licensing documents.

## SHA-256

- Installer: `5A71F18B5AF242D96118DCD49A07FFB63507EDA26F19383F98B93DCA00342914`
- Portable ZIP: `F30EC568DB110EFC8EB60D0EDA69C39EA98D2B1AEB8ADA007F3DABC67BB80DD0`
- Source ZIP: `E16753287BE0544E28B078B9BEC3AA634AA1E390A03BB8185A073F36383296F9`

See [LICENSE](LICENSE) and [third-party notices](THIRD_PARTY_NOTICES.md).
