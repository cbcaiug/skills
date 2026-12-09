#!/usr/bin/env python3
"""Regression tests for effective-PPI calculations."""
import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from figure_resolution import calculate_effective_ppi,evaluate_resolution
class FigureResolutionTests(unittest.TestCase):
 def test_photo_300_passes(self):
  r=evaluate_resolution("photograph",2400,1600,203.2,135.4666667)
  self.assertTrue(r.passed);self.assertAlmostEqual(r.ppi_x,300,places=1);self.assertAlmostEqual(r.ppi_y,300,places=1)
 def test_photo_below_300_fails(self):
  r=evaluate_resolution("photograph",1600,1200,203.2,152.4)
  self.assertFalse(r.passed);self.assertAlmostEqual(r.minimum_ppi,200,places=1)
 def test_diagram_600_floor(self):
  self.assertTrue(evaluate_resolution("raster-diagram",4800,3600,203.2,152.4).passed)
  self.assertFalse(evaluate_resolution("raster-diagram",2400,1800,203.2,152.4).passed)
 def test_both_axes_must_pass(self):
  r=evaluate_resolution("raster-diagram",4800,1800,203.2,152.4)
  self.assertGreaterEqual(r.ppi_x,600);self.assertLess(r.ppi_y,600);self.assertFalse(r.passed)
 def test_invalid_dimensions(self):
  with self.assertRaises(ValueError):calculate_effective_ppi(0,100,100,100)
  with self.assertRaises(ValueError):calculate_effective_ppi(100,100,0,100)
 def test_vector_not_raster(self):
  with self.assertRaises(ValueError):evaluate_resolution("vector",1000,1000,100,100)
if __name__=="__main__":unittest.main()
