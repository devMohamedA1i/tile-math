"""CLI for geo-tile-math."""

from __future__ import annotations

import argparse
import json

from . import __version__
from .core import latlon_to_tile, quadkey, tile_bbox, tile_center


def build_parser():
    p = argparse.ArgumentParser(prog="geo-tile-math", description="Slippy-map tile calculations.")
    sub = p.add_subparsers(dest="command", required=True)
    convert = sub.add_parser("latlon", help="lat,lon -> tile")
    convert.add_argument("point")
    convert.add_argument("--zoom", type=int, default=10)
    bbox_cmd = sub.add_parser("bbox", help="tile -> bbox")
    bbox_cmd.add_argument("tile", help="z/x/y")
    center = sub.add_parser("center", help="tile -> center lat,lon")
    center.add_argument("tile")
    for cmd in (convert, bbox_cmd, center):
        cmd.add_argument("--json", action="store_true")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def _parse_tile(text):
    z, x, y = (int(v) for v in str(text).split("/"))
    return x, y, z


def main(argv=None):
    args = build_parser().parse_args(argv)
    if args.command == "latlon":
        lat_text, _, lon_text = args.point.partition(",")
        tile = latlon_to_tile(float(lat_text), float(lon_text), args.zoom)
        result = {**tile, "quadkey": quadkey(tile["x"], tile["y"], tile["z"])}
    elif args.command == "bbox":
        x, y, z = _parse_tile(args.tile)
        result = tile_bbox(x, y, z)
    else:
        x, y, z = _parse_tile(args.tile)
        result = tile_center(x, y, z)
    print(json.dumps(result, indent=2) if args.json else result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
