#!/usr/bin/env python3
"""Regression tests for effective-PPI calculations."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from figure_resolution import calculate_effective_ppi, evaluate_resolution  # noqa: E402  # pyright: ignore[reportMissingImports]


class FigureResolutionTests(unittest.TestCase):
    def test_photo_above_300_ppi_passes(self):
        # Keep a small margin above the floor to avoid floating-point boundary ambiguity.
        result = evaluate_resolution("photograph", 2408, 1610, 203.2, 135.4666667)
        self.assertTrue(result.passed)
        self.assertGreaterEqual(result.ppi_x, 300)
        self.assertGreaterEqual(result.ppi_y, 300)

    def test_photo_below_300_ppi_fails(self):
        result = evaluate_resolution("photograph", 1600, 1200, 203.2, 152.4)
        self.assertFalse(result.passed)
        self.assertAlmostEqual(result.minimum_ppi, 200.0, places=1)

    def test_diagram_above_600_ppi_passes(self):
        # Both axes clear the 600 PPI floor rather than relying on rounded equality.
        result = evaluate_resolution("raster-diagram", 4810, 3610, 203.2, 152.4)
        self.assertTrue(result.passed)
        self.assertGreaterEqual(result.ppi_x, 600)
        self.assertGreaterEqual(result.ppi_y, 600)

    def test_diagram_below_600_ppi_fails(self):
        result = evaluate_resolution("raster-diagram", 2400, 1800, 203.2, 152.4)
        self.assertFalse(result.passed)

    def test_both_axes_must_pass(self):
        result = evaluate_resolution("raster-diagram", 4810, 1800, 203.2, 152.4)
        self.assertGreaterEqual(result.ppi_x, 600)
        self.assertLess(result.ppi_y, 600)
        self.assertFalse(result.passed)

    def test_invalid_dimensions_are_rejected(self):
        with self.assertRaises(ValueError):
            calculate_effective_ppi(0, 100, 100, 100)
        with self.assertRaises(ValueError):
            calculate_effective_ppi(100, 100, 0, 100)

    def test_vector_is_not_a_raster_asset_type(self):
        with self.assertRaises(ValueError):
            evaluate_resolution("vector", 1000, 1000, 100, 100)


if __name__ == "__main__":
    unittest.main()
