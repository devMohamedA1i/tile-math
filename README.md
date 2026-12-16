# geo-tile-math

Slippy-map Web Mercator (`z/x/y`) tile coordinates, bounding boxes, zoom conversion, ground resolution, and Bing quadkeys. A Python package for geospatial geometry, spatial indexing, and routing that runs locally, with a test suite designed to pass completely offline.

## Problem

Tile math errors place maps wrong by half the world. This toolkit implements the standard formulas with latitude clamping to ±85.05112878°.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. lat/lon to tile:

```bash
geo-tile-math latlon "48.85,2.35" --zoom 12 --json
```

3. Tile bbox:

```bash
geo-tile-math bbox 12/2135/1470 --json
```

## Architecture

Longitude maps linearly; latitude uses the Mercator `ln(tan+sec)` form. Zoom changes walk parent/child chains; quadkeys interleave x/y bits most-significant first.

## Usage

```python
from geo_tile_math import latlon_to_tile, tile_bbox

tile = latlon_to_tile(48.85, 2.35, 12)
print(tile_bbox(tile["x"], tile["y"], tile["z"]))
```

CLI commands: `latlon LAT,LON [--zoom N]`, `bbox Z/X/Y`, and `center Z/X/Y`, each with `--json`.

## License

Apache-2.0. See [LICENSE](LICENSE).
