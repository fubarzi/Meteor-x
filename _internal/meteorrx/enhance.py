"""Optional image enhancements applied to the view (and to saved copies), never to the decoded originals.

- `colour()`   : colorimetric correction of an RGB composite. MSU-MR composites come out flat and greenish
                 because the three channels have different gains and a haze offset; each channel is stretched
                 on its own percentiles (which white-balances the scene), then saturation and gamma are
                 nudged. Missing (black) pixels stay black.
- `infrared()` : contrast-limited adaptive histogram equalisation (CLAHE) for an infrared channel, where the
                 useful range is a narrow band of cloud-top temperatures. Tiles are equalised separately with
                 a clip limit (so flat sea does not turn into amplified noise) and blended bilinearly, which
                 brings out cloud structure without the blotching of a global equalisation.

Decoded passes use `lrpt.fill_missing`, which knows the 8-line / 112-column
segment structure of the MSU-MR stream. Saved and mapped images can instead
use `fix_missing_scan_lines` to repair black gaps and lost scan bands in the displayed image.
"""
from __future__ import annotations

import numpy as np
from numba import njit


def _valid(img: np.ndarray) -> np.ndarray:
    """Mask of decoded pixels (black = missing)."""
    return img.max(axis=2) > 0 if img.ndim == 3 else img > 0


@njit(nogil=True)
def _accumulate_gap_line(image, valid, sums, counts, y0, x0, dy, dx, max_gap):
    """Interpolate a bounded black run along one image direction."""
    height, width, channels = image.shape
    y, x = y0, x0
    previous_y, previous_x = -1, -1
    run = 0
    while 0 <= y < height and 0 <= x < width:
        if valid[y, x]:
            if previous_y >= 0 and 0 < run <= max_gap:
                for i in range(1, run + 1):
                    yy, xx = previous_y + i * dy, previous_x + i * dx
                    fraction = i / (run + 1)
                    for channel in range(channels):
                        sums[yy, xx, channel] += (
                            image[previous_y, previous_x, channel] * (1.0 - fraction) +
                            image[y, x, channel] * fraction)
                    counts[yy, xx] += 1
            previous_y, previous_x = y, x
            run = 0
        elif previous_y >= 0:
            run += 1
        y += dy
        x += dx


@njit(nogil=True)
def _repair_short_black_gaps(image, valid, max_gap):
    height, width, channels = image.shape
    sums = np.zeros((height, width, channels), np.float32)
    counts = np.zeros((height, width), np.uint8)
    for y in range(height):
        _accumulate_gap_line(image, valid, sums, counts, y, 0, 0, 1, max_gap)
    for x in range(width):
        _accumulate_gap_line(image, valid, sums, counts, 0, x, 1, 0, max_gap)
        _accumulate_gap_line(image, valid, sums, counts, 0, x, 1, 1, max_gap)
        _accumulate_gap_line(image, valid, sums, counts, 0, x, 1, -1, max_gap)
    for y in range(1, height):
        _accumulate_gap_line(image, valid, sums, counts, y, 0, 1, 1, max_gap)
        _accumulate_gap_line(image, valid, sums, counts, y, width - 1, 1, -1, max_gap)
    result = image.copy()
    for y in range(height):
        for x in range(width):
            if counts[y, x]:
                for channel in range(channels):
                    value = sums[y, x, channel] / counts[y, x]
                    result[y, x, channel] = min(255, max(1, int(value + 0.5)))
    return result


def _repair_broad_black_bands(image: np.ndarray, max_lines: int = 320) -> np.ndarray:
    """Estimate full-width lost scan bands from intact texture on both sides."""
    valid = _valid(image)
    coverage = valid.mean(axis=1)
    missing = coverage < 0.03
    edges = np.flatnonzero(np.diff(np.r_[False, missing, False].astype(np.int8)))
    result = image.copy()
    for first, last in zip(edges[::2], edges[1::2]):
        if last - first < 16:
            continue
        start, end = int(first), int(last)
        # Lost frames often leave fragmentary rows at either boundary of a
        # completely black band. Include those damaged edges in the repair.
        while start > max(0, first - 64) and coverage[start - 1] < 0.9:
            start -= 1
        while end < min(len(image), last + 64) and coverage[end] < 0.9:
            end += 1
        n = end - start
        if n > max_lines or start == 0 or end == len(image):
            continue
        top_start = max(0, start - 2 * n)
        bottom_end = min(len(image), end + 2 * n)
        top_rows = np.flatnonzero(coverage[top_start:start] > 0.65) + top_start
        bottom_rows = np.flatnonzero(coverage[end:bottom_end] > 0.65) + end
        if (len(top_rows) < 4 or len(bottom_rows) < 4 or
                start - top_rows[-1] > 32 or bottom_rows[0] - end > 32):
            continue
        # Reflect real rows into the gap. If one side has too little intact
        # texture, fade its contribution out before those rows would repeat.
        distance = np.arange(n)
        top_length = min(n, len(top_rows))
        bottom_length = min(n, len(bottom_rows))
        top = image[top_rows[-1 - np.minimum(distance, top_length - 1)]]
        bottom = image[bottom_rows[np.minimum(distance[::-1], bottom_length - 1)]]
        t = ((np.arange(n, dtype=np.float32) + 1) / (n + 1))[:, None]
        blend = t * t * (3 - 2 * t)
        top_support = np.clip((top_length - distance) / min(16, top_length), 0, 1)[:, None]
        bottom_support = np.clip((bottom_length - distance[::-1]) /
                                 min(16, bottom_length), 0, 1)[:, None]
        top_weight = (1 - blend) * top_support
        bottom_weight = blend * bottom_support
        if image.ndim == 3:
            top_weight = top_weight[:, :, None]
            bottom_weight = bottom_weight[:, :, None]
        values = ((top.astype(np.float32) * top_weight +
                   bottom.astype(np.float32) * bottom_weight) /
                  np.maximum(top_weight + bottom_weight, 1e-6))
        top_valid = _valid(top)
        bottom_valid = _valid(bottom)
        values = np.where((~top_valid & bottom_valid)[..., None] if image.ndim == 3
                          else (~top_valid & bottom_valid), bottom, values)
        values = np.where((top_valid & ~bottom_valid)[..., None] if image.ndim == 3
                          else (top_valid & ~bottom_valid), top, values)
        fill = ~valid[start:end] & (top_valid | bottom_valid)
        result[start:end][fill] = np.rint(np.clip(values[fill], 1, 255)).astype(np.uint8)
    return result


def fix_missing_scan_lines(img: np.ndarray, max_gap: int = 32) -> np.ndarray:
    """Fill bounded black lines and scan bands in any displayed image.

    Only gaps bracketed by real image pixels are estimated; very broad missing
    regions and the black exterior remain untouched. Originals are unchanged.
    """
    if img.ndim not in (2, 3) or img.dtype != np.uint8 or not 1 <= max_gap <= 64:
        return img.copy()
    image = np.ascontiguousarray(_repair_broad_black_bands(img))
    image = image[:, :, None] if img.ndim == 2 else image
    repaired = _repair_short_black_gaps(image, np.ascontiguousarray(_valid(img)), max_gap)
    return repaired[:, :, 0] if img.ndim == 2 else repaired


def colour(rgb: np.ndarray, lo_pct: float = 0.5, hi_pct: float = 99.5, balance: float = 0.35,
           saturation: float = 1.12, gamma: float = 1.0) -> np.ndarray:
    """Colorimetric enhancement of an RGB composite (H, W, 3) uint8. Returns a new image.

    The contrast stretch is computed over the three channels together, so the hue of the scene is kept;
    `balance` then blends in a per-channel stretch (0 = none, 1 = full grey-world white balance), which
    lifts the haze cast without turning vegetation acid-yellow. Missing pixels stay black."""
    if rgb.ndim != 3 or rgb.shape[2] != 3:
        return rgb
    m = _valid(rgb)
    if m.sum() < 100:
        return rgb
    allv = rgb[m].astype(np.float32)
    glo, ghi = np.percentile(allv, [lo_pct, hi_pct])
    if ghi <= glo:
        ghi = glo + 1.0
    out = np.zeros(rgb.shape, np.float32)
    for c in range(3):
        x = rgb[:, :, c].astype(np.float32)
        v = rgb[:, :, c][m].astype(np.float32)
        lo, hi = np.percentile(v, [lo_pct, hi_pct])
        if hi <= lo:
            hi = lo + 1.0
        shared = (x - glo) * (255.0 / (ghi - glo))
        perchan = (x - lo) * (255.0 / (hi - lo))
        out[:, :, c] = shared + (perchan - shared) * balance
    out = np.clip(out, 0, 255)
    if saturation != 1.0:
        luma = out @ np.array([0.299, 0.587, 0.114], np.float32)
        out = np.clip(luma[:, :, None] + (out - luma[:, :, None]) * saturation, 0, 255)
    if gamma and gamma != 1.0:
        out = 255.0 * np.power(out / 255.0, gamma)
    out = np.clip(out, 0, 255).astype(np.uint8)
    out[~m] = 0
    return out


def _clahe_grey(img: np.ndarray, tiles: int = 8, clip: float = 3.0) -> np.ndarray:
    """Contrast-limited adaptive histogram equalisation on the valid pixels of a grey image."""
    h, w = img.shape
    ty, tx = max(1, min(tiles, h // 16)), max(1, min(tiles, w // 16))
    ys = np.linspace(0, h, ty + 1).astype(int)
    xs = np.linspace(0, w, tx + 1).astype(int)
    maps = np.zeros((ty, tx, 256), np.float32)
    ident = np.arange(256, dtype=np.float32)
    for i in range(ty):
        for j in range(tx):
            tile = img[ys[i]:ys[i + 1], xs[j]:xs[j + 1]]
            v = tile[tile > 0]
            if v.size < 64:
                maps[i, j] = ident
                continue
            hist = np.bincount(v, minlength=256).astype(np.float32)
            limit = max(1.0, clip * v.size / 256.0)          # contrast limit, excess spread evenly
            excess = np.maximum(hist - limit, 0).sum()
            hist = np.minimum(hist, limit) + excess / 256.0
            cdf = np.cumsum(hist)
            cdf = (cdf - cdf[0]) / max(cdf[-1] - cdf[0], 1e-6)
            maps[i, j] = np.clip(cdf * 255.0, 0, 255)
    # centres of the tiles, then bilinear blending of the four surrounding maps
    cy = (ys[:-1] + ys[1:] - 1) / 2.0
    cx = (xs[:-1] + xs[1:] - 1) / 2.0
    yy = np.arange(h, dtype=np.float32)
    xx = np.arange(w, dtype=np.float32)
    iy = np.clip(np.searchsorted(cy, yy) - 1, 0, max(ty - 2, 0))
    ix = np.clip(np.searchsorted(cx, xx) - 1, 0, max(tx - 2, 0))
    fy = np.zeros(h, np.float32) if ty == 1 else np.clip((yy - cy[iy]) / np.maximum(cy[iy + 1] - cy[iy], 1e-6), 0, 1)
    fx = np.zeros(w, np.float32) if tx == 1 else np.clip((xx - cx[ix]) / np.maximum(cx[ix + 1] - cx[ix], 1e-6), 0, 1)
    iy2 = iy if ty == 1 else iy + 1
    ix2 = ix if tx == 1 else ix + 1
    out = np.empty((h, w), np.float32)
    for row in range(h):
        g = img[row]
        a = maps[iy[row], ix][np.arange(w), g]
        b = maps[iy[row], ix2][np.arange(w), g]
        c = maps[iy2[row], ix][np.arange(w), g]
        d = maps[iy2[row], ix2][np.arange(w), g]
        top = a + (b - a) * fx
        bot = c + (d - c) * fx
        out[row] = top + (bot - top) * fy[row]
    return np.clip(out, 0, 255).astype(np.uint8)


def infrared(img: np.ndarray, tiles: int = 8, clip: float = 3.0) -> np.ndarray:
    """Infrared enhancement (CLAHE) of a grey channel (H, W) uint8. Returns a new image, black preserved."""
    if img.ndim != 2 or img.shape[0] < 16 or img.shape[1] < 16:
        return img
    m = img > 0
    if m.sum() < 100:
        return img
    out = _clahe_grey(img, tiles, clip)
    out[~m] = 0
    return out


def apply(img: np.ndarray, colour_on: bool = False, infrared_on: bool = False) -> np.ndarray:
    """Apply the selected enhancements to a grey or RGB image, in the order that makes sense."""
    if img.ndim == 3:
        return colour(img) if colour_on else img
    return infrared(img) if infrared_on else img
