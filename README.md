# METEOR-X Overdrive

Windows 64-bit receiver for Meteor-M LRPT weather satellite imagery.

## Clean downloads

- [Windows installer](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.12-overdrive-2026.12.18.3/METEOR-X-Overdrive-4.0.12-build-2026.12.18.3-Setup-win64.exe)
- [Portable ZIP](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.12-overdrive-2026.12.18.3/METEOR-X-Overdrive-4.0.12-build-2026.12.18.3-Portable-win64.zip)
- [Source ZIP](https://github.com/fubarzi/Meteor-x/releases/download/v4.0.12-overdrive-2026.12.18.3/METEOR-X-Overdrive-4.0.12-build-2026.12.18.3-Source.zip)

These packages contain version 4.0.12, build 2026.12.18.3. The installer preserves an existing `meteorrx.ini`. The portable ZIP includes the app, generic INI, drivers, and documentation. The public packages contain no personal station settings, receiver profiles, recordings, images, logs, or cache. New installations start with example coordinates 0, 0 and callsign `GROUND STATION`.

## What's new

- Every Next passes table row now uses its satellite's colour, including the selected row: green for M2-3 and blue for M2-4.

- The empty Received Image panel shows a larger METEOR satellite downlink scene with Australia, a dish, and RTL-SDR receivers. The “AWAITING IMAGE DOWNLINK” prompt remains below it.
- The tracker colours the next-pass preview green for M2-3 and blue for M2-4.
- Saved CADU files show decode progress and reuse existing decoded products.
- The spectrum view has a blue-to-red power trace and a subtle fill.
- Received imagery offers more RGB orderings and image products, with a city text size control.

Read the [setup and first-reception tutorial](TUTORIAL.md) before receiving. See [LICENSE](LICENSE) and [third-party notices](THIRD_PARTY_NOTICES.md) for licensing and attribution.

## SHA-256

- Installer: `2A8EB838E46CB7BAF57E037F5F640B1F2D5B309333E15EDC8132C0926C32F518`
- Portable ZIP: `D674D3791184DA2E36A41B722661015C611FFE193770A2F423279CA11ADDBCA8`
- Source ZIP: `E70169C3C9FF786310D180AE4F988EC3E32607A49AE81E058DE0033C3A08938C`

