"""Checks for optional scan-gap repair in displayed and mapped images."""
import os
import sys
import unittest
from types import SimpleNamespace
from unittest.mock import Mock

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "_internal"))
from meteorrx import enhance, mosaic


class ImageGapRepairTests(unittest.TestCase):
    def test_repairs_short_line_without_expanding_black_background(self):
        image = np.zeros((35, 45, 3), np.uint8)
        image[5:30, 6:38] = (55, 120, 190)
        image[16:19, 6:38] = 0

        fixed = enhance.fix_missing_scan_lines(image)

        self.assertTrue((fixed[16:19, 6:38] == (55, 120, 190)).all())
        self.assertFalse(fixed[:5].any())
        self.assertFalse(fixed[:, :6].any())
        self.assertFalse(image[16:19, 6:38].any())

    def test_broad_gap_stays_black(self):
        image = np.full((800, 50), 90, np.uint8)
        image[200:600] = 0

        fixed = enhance.fix_missing_scan_lines(image)

        self.assertFalse(fixed[250:550].any())
        self.assertTrue((fixed[:200] == 90).all())

    def test_wide_lost_scan_band_uses_image_on_both_sides(self):
        image = np.full((400, 48, 3), (55, 120, 190), np.uint8)
        image[48:72, :36] = 0  # fragmentary rows above the lost band
        image[72:208] = 0
        image[208:] = (105, 150, 205)

        fixed = enhance.fix_missing_scan_lines(image)

        self.assertTrue(fixed[72:208].all())
        self.assertTrue((fixed[75, 10] != fixed[190, 10]).any())
        self.assertFalse(image[72:208].any())

    def test_mapped_view_uses_same_repair(self):
        image = np.zeros((35, 45, 3), np.uint8)
        image[5:30, 6:38] = (55, 120, 190)
        image[16:19, 6:38] = 0
        bounds = (-1, 1, -1, 1, 1, 0.1, 45, 35, 0)

        fixed = mosaic.render_composite(
            image, bounds, cities=False, fix_missing_scan_lines=True)

        self.assertTrue((fixed[16:19, 6:38] == (55, 120, 190)).all())
        self.assertFalse(image[16:19, 6:38].any())

    def test_opened_image_preview_uses_repair_without_changing_source(self):
        from meteorrx.gui import MainWindow, T

        image = np.zeros((35, 45, 3), np.uint8)
        image[5:30, 6:38] = (55, 120, 190)
        image[16:19, 6:38] = 0
        dialog = SimpleNamespace(
            _saved_source=image, _opened_image_path="example.png",
            enh={"saved_fill": True, "colour": False, "infrared": False},
            chk_mirror=SimpleNamespace(isChecked=lambda: False),
            view=SimpleNamespace(show_array=Mock()), img_info=Mock(),
            btn_clear_image=Mock(), btn_full_image=Mock(),
            full_image_dlg=None, t=T["en"])

        MainWindow._refresh_saved_image(dialog)

        self.assertTrue((dialog._shown[16:19, 6:38] == (55, 120, 190)).all())
        self.assertFalse(image[16:19, 6:38].any())
        dialog.view.show_array.assert_called_once()

    def test_composite_menu_shows_scan_line_control(self):
        os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from PySide6.QtWidgets import QApplication, QCheckBox, QWidget
        from meteorrx.gui import CompositeDialog, T

        app = QApplication.instance() or QApplication([])
        parent = QWidget()
        parent.cfg = SimpleNamespace(map_text_scale=2.0)
        dialog = CompositeDialog(parent, T["en"])
        dialog._open_enhancements()
        labels = [box.text() for box in dialog.enhancement_dialog.findChildren(QCheckBox)]
        self.assertIn("Fix missing scan lines", labels)
        parent._composite_enh = {}
        parent._save_window_state = Mock()
        dialog._set_option("fill", True)
        self.assertTrue(parent._composite_enh["fill"])
        parent._save_window_state.assert_called_once()
        reopened = CompositeDialog(parent, T["en"])
        self.assertTrue(reopened.options["fill"])
        reopened.close()
        dialog.close()
        app.processEvents()


if __name__ == "__main__":
    unittest.main()
