# Third-party notices

The application package includes the **GNU General Public License version 3**
in `LICENSE`.

Copyright (C) 2026 Stephan, 9H2WB / F5OWB.

MeteorRX bundles the third-party components listed below. Each remains under
its own licence.

## Algorithms

The **demodulation and timing-recovery chain** — polyphase channelizer, OQPSK demodulator (Farrow
interpolator, AGC, FLL, RRC, Costas loop, Mueller & Müller timing recovery) — is implemented in
Python with Numba. It follows the published CCSDS and Meteor-M LRPT specifications. The open-source
decoders **SatDump** and **meteor_demod / meteor_decode** (dbdexter-dev) were consulted for signal
parameters and for cross-checking decoded output.

The **forward-error-correction codecs** — convolutional encoder and Viterbi decoder (K=7, rate 1/2),
and the Reed-Solomon (255,223) codec — are an independent implementation of the published **CCSDS
channel-coding standard** (CCSDS 131.0-B), whose field polynomial, dual basis, first consecutive root
and primitive element fully determine the codec.

## Map overlay data (bundled in `meteorrx/data/`)

| File | Content | Licence | Source |
|---|---|---|---|
| `coastline.bin.gz` | Natural Earth 1:10m coastline, packed to float32 polylines | Public domain | https://www.naturalearthdata.com |
| `cities.tsv.gz` | GeoNames populated places ≥ 50 000 inhabitants | CC BY 4.0 | https://www.geonames.org |
| `towns.tsv.gz` | GeoNames cities500 populated places for the weather header location label | CC BY 4.0 | https://download.geonames.org/export/dump/ |
| `font.bin.gz` | DejaVu Sans Bold 15 px, baked to 1-bit glyphs | DejaVu Fonts License (permissive) | https://dejavu-fonts.github.io |

The GeoNames attribution required by CC BY 4.0 is shown in the application when
overlays are used (`meteorrx.overlay.ATTRIBUTION`) and in the weather header
tooltip when a location name is shown.

## Bundled in the Windows package

| Component | Licence | Source |
|---|---|---|
| `rtlsdr.dll` — RTL-SDR Blog driver library v1.3.6 (x64) | GPL-2.0-or-later | https://github.com/rtlsdrblog/rtl-sdr-blog (tag v1.3.6) |
| `airspy.dll` — Airspy Mini / R2 library (x64), from SatDump | BSD-3-Clause and MIT components | https://github.com/airspy/airspyone_host |
| `hackrf.dll` — HackRF One library (x64), from SatDump | BSD-3-Clause | https://github.com/greatscottgadgets/hackrf |
| `libusb-1.0.dll` — USB library for Airspy and HackRF | LGPL-2.1-or-later | https://github.com/libusb/libusb |
| `pthreadVC3.dll` — pthreads-win32 | LGPL | https://sourceware.org/pthreads-win32/ |
| `zadig.exe` — Zadig 2.9 (libwdi v1.5.1), signed by Akeo Consulting | GPL-3.0 | https://github.com/pbatard/libwdi (tag v1.5.1) |
| Python 3.12 runtime | PSF License | https://www.python.org |
| NumPy | BSD-3-Clause | https://numpy.org |
| Numba, llvmlite | BSD-2-Clause | https://numba.pydata.org |
| PySide6 / Qt 6 | LGPL-3.0 | https://www.qt.io/qt-for-python |
| sgp4 | MIT | https://pypi.org/project/sgp4/ |
| certifi | MPL-2.0 | https://pypi.org/project/certifi/ |

**GPL components.** `rtlsdr.dll` (GPL-2.0-or-later) and `zadig.exe` (GPL-3.0) are redistributed
unmodified under their own terms. Their complete corresponding source is available at the URLs above
and is identified, with SHA-256 checksums, in the `SOURCE.txt` file shipped beside each binary in the
package. `zadig.exe` runs as a separate program; `rtlsdr.dll` is loaded dynamically at runtime. These
components are not part of the Author's work and remain under their own licences.

The Airspy and HackRF libraries are also loaded dynamically at runtime. Their
sources, binary SHA-256 hashes and license locations are recorded in the
`drivers/airspy` and `drivers/hackrf` folders. The Airspy license text and
libusb LGPL text are included there.

**LGPL component.** Qt / PySide6 is used as a dynamically-linked library under the LGPL-3.0; a user
may replace it with a compatible version. Its source is available at the URL above.

## Used from other installed programs (not distributed)

- SDRplay API 3.x (`sdrplay_api.dll`, proprietary, installed separately from sdrplay.com)
- `LimeSuite.dll` (Apache-2.0) of an SDR program the user has installed
  (SatDump, SDR++, PothosSDR). MeteorRX loads it if present but does not distribute it.

