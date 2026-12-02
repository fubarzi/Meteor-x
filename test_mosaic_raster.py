"""Regression checks for projected swath gaps and missing source data."""
import os
import sys
import unittest
from unittest import mock

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "_internal"))
from meteorrx import mosaic


class MosaicRasterTests(unittest.TestCase):
    def test_wide_projected_spacing_is_interpolated(self):
        # Near the horizon, neighboring scan samples can be four map pixels
        # apart. A fixed-radius hole filler leaves visible stripes there.
        h, w = 5, 6
        xy = np.empty((h, w, 2), np.float32)
        xy[:, :, 0] = np.arange(w)[None, :] * 4 + 2
        xy[:, :, 1] = np.arange(h)[:, None] * 3 + 2
        valid = np.ones((h, w), dtype=np.bool_)
        img = np.full((h, w, 3), 160, np.uint8)
        raw = np.full((h, w, 3), 90, np.uint8)
        result = np.zeros((18, 26, 3), np.float32)
        raw_result = np.zeros_like(result)
        opacity = np.zeros(result.shape[:2], np.float32)
        covered = np.zeros(result.shape[:2], np.bool_)

        mosaic._fill_scan_gaps(result, raw_result, opacity, covered, xy, valid,
                               img, raw, np.ones(w, np.float32),
                               np.ones(h, np.float32))

        self.assertTrue(covered[2:15, 2:23].all())
        self.assertTrue((result[2:15, 2:23] == 160).all())
        self.assertTrue((raw_result[2:15, 2:23] == 90).all())
        self.assertTrue((opacity[2:15, 2:23] == 1).all())
        self.assertFalse(covered[:2].any())
        self.assertFalse(covered[:, :2].any())

    def test_missing_scan_line_is_not_bridged(self):
        h, w = 5, 6
        xy = np.empty((h, w, 2), np.float32)
        xy[:, :, 0] = np.arange(w)[None, :] * 4 + 2
        xy[:, :, 1] = np.arange(h)[:, None] * 3 + 2
        valid = np.ones((h, w), dtype=np.bool_)
        valid[2] = False
        img = np.full((h, w, 3), 160, np.uint8)
        raw = img.copy()
        result = np.zeros((18, 26, 3), np.float32)
        raw_result = np.zeros_like(result)
        opacity = np.zeros(result.shape[:2], np.float32)
        covered = np.zeros(result.shape[:2], np.bool_)

        mosaic._fill_scan_gaps(result, raw_result, opacity, covered, xy, valid,
                               img, raw, np.ones(w, np.float32),
                               np.ones(h, np.float32))

        self.assertFalse(covered[6:11].any())

    def test_projected_samples_use_same_interpolation_as_gap_pixels(self):
        # A rounded source sample can land inside a neighboring scan cell.
        # Keeping that splat while interpolating only the holes makes a
        # repeated bright/dark pattern near magnified swath edges.
        xy = np.array([[[2, 2], [6, 2]], [[2, 6], [6, 6]]], np.float32)
        valid = np.ones((2, 2), np.bool_)
        img = np.array([[[0, 0, 0], [100, 100, 100]],
                        [[0, 0, 0], [100, 100, 100]]], np.uint8)
        result = np.zeros((9, 9, 3), np.float32)
        raw_result = np.zeros_like(result)
        opacity = np.zeros((9, 9), np.float32)
        covered = np.zeros((9, 9), np.bool_)
        result[4, 4] = 255  # previously retained rounded forward sample
        covered[4, 4] = True

        mosaic._fill_scan_gaps(result, raw_result, opacity, covered, xy, valid,
                               img, img, np.ones(2, np.float32),
                               np.ones(2, np.float32))

        self.assertAlmostEqual(float(result[4, 4, 0]), 50.0)
        self.assertTrue(covered[4, 4])

    def test_projected_quad_is_sampled_bilinearly(self):
        xy = np.array([[[2, 2], [6, 2]], [[2, 6], [6, 6]]], np.float32)
        valid = np.ones((2, 2), np.bool_)
        img = np.zeros((2, 2, 3), np.uint8)
        img[1, 1] = 100
        result = np.zeros((9, 9, 3), np.float32)
        raw_result = np.zeros_like(result)
        opacity = np.zeros((9, 9), np.float32)
        covered = np.zeros((9, 9), np.bool_)

        mosaic._fill_scan_gaps(result, raw_result, opacity, covered, xy, valid,
                               img, img, np.ones(2, np.float32),
                               np.ones(2, np.float32))

        self.assertAlmostEqual(float(result[4, 4, 0]), 25.0)
        self.assertAlmostEqual(float(raw_result[4, 4, 0]), 25.0)

    def test_valid_black_display_pixel_stays_in_swath(self):
        img = np.zeros((2, 2, 3), np.uint8)
        raw = np.full((2, 2, 3), 100, np.uint8)
        bounds = (0, 8, 0, 8, 1, 1, 9, 9, 4)
        lat = np.array([[6, 6], [2, 2]], np.float64)
        lon = np.array([[2, 6], [2, 6]], np.float64)
        with mock.patch.object(mosaic.geo, 'scan_angles', return_value=np.zeros(2)), \
                mock.patch.object(mosaic.geo, 'look_latlon', return_value=(lat, lon)):
            result = mosaic._raster_pass(img, raw, object(), 110.1, bounds)

        self.assertIsNotNone(result)
        display, source, alpha = result
        self.assertGreater(float(alpha[4, 4]), 0)
        self.assertEqual(float(display[4, 4, 0]), 0)
        self.assertEqual(float(source[4, 4, 0]), 100)


if __name__ == "__main__":
    unittest.main()
