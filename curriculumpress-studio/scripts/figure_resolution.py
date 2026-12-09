#!/usr/bin/env python3
"""Calculate effective PPI at final placement size for raster coursebook figures."""
from __future__ import annotations
import argparse
from dataclasses import dataclass
THRESHOLDS_PPI={"photograph":300,"raster-diagram":600}
@dataclass(frozen=True)
class ResolutionResult:
    ppi_x:float
    ppi_y:float
    minimum_ppi:float
    threshold_ppi:int
    passed:bool
def calculate_effective_ppi(pixel_width:int,pixel_height:int,placed_width_mm:float,placed_height_mm:float)->tuple[float,float]:
    if isinstance(pixel_width,bool) or isinstance(pixel_height,bool) or not isinstance(pixel_width,int) or not isinstance(pixel_height,int):
        raise ValueError("Pixel dimensions must be positive integers.")
    if pixel_width<=0 or pixel_height<=0 or placed_width_mm<=0 or placed_height_mm<=0:
        raise ValueError("Pixel and placed dimensions must be positive.")
    return pixel_width/(placed_width_mm/25.4),pixel_height/(placed_height_mm/25.4)
def evaluate_resolution(asset_type:str,pixel_width:int,pixel_height:int,placed_width_mm:float,placed_height_mm:float)->ResolutionResult:
    if asset_type not in THRESHOLDS_PPI: raise ValueError(f"Unsupported raster asset type: {asset_type}")
    x,y=calculate_effective_ppi(pixel_width,pixel_height,placed_width_mm,placed_height_mm)
    threshold=THRESHOLDS_PPI[asset_type]
    return ResolutionResult(x,y,min(x,y),threshold,x>=threshold and y>=threshold)
def positive_int(value:str)->int:
    try:n=int(value)
    except ValueError as exc:raise argparse.ArgumentTypeError("must be a whole number") from exc
    if n<=0:raise argparse.ArgumentTypeError("must be greater than zero")
    return n
def positive_float(value:str)->float:
    try:n=float(value)
    except ValueError as exc:raise argparse.ArgumentTypeError("must be a number") from exc
    if n<=0:raise argparse.ArgumentTypeError("must be greater than zero")
    return n
def main()->int:
    p=argparse.ArgumentParser(description="Check effective PPI at final placed size.")
    p.add_argument("--asset-type",required=True,choices=tuple(THRESHOLDS_PPI))
    p.add_argument("--pixel-width",required=True,type=positive_int,help="post-crop pixel width")
    p.add_argument("--pixel-height",required=True,type=positive_int,help="post-crop pixel height")
    p.add_argument("--placed-width-mm",required=True,type=positive_float)
    p.add_argument("--placed-height-mm",required=True,type=positive_float)
    a=p.parse_args()
    r=evaluate_resolution(a.asset_type,a.pixel_width,a.pixel_height,a.placed_width_mm,a.placed_height_mm)
    print("Resolution gate: "+("PASS" if r.passed else "FAIL"))
    print(f"Effective horizontal PPI: {r.ppi_x:.1f}")
    print(f"Effective vertical PPI: {r.ppi_y:.1f}")
    print(f"Required floor: {r.threshold_ppi} PPI on both axes")
    return 0 if r.passed else 1
if __name__=="__main__":raise SystemExit(main())
