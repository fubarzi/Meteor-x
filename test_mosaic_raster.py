"""Regression checks for projected swath gaps and missing source data."""
import os
import sys
import unittest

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


if __name__ == "__main__":
    unittest.main()
