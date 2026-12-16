import json

from geo_tile_math import (
    ground_resolution_m,
    latlon_to_tile,
    quadkey,
    quadkey_to_tile,
    tile_bbox,
    tile_center,
)
from geo_tile_math.cli import main


def test_known_tiles():
    # Null island at zoom 10
    tile = latlon_to_tile(0, 0, 10)
    assert tile == {"x": 512, "y": 512, "z": 10}
    bbox = tile_bbox(512, 512, 10)
    assert bbox["west"] == 0.0 and bbox["north"] == 0.0
    center = tile_center(512, 512, 10)
    assert center["lon"] == 0.17578125
    assert quadkey_to_tile(quadkey(3, 5, 3)) == {"x": 3, "y": 5, "z": 3}
    assert abs(ground_resolution_m(0, 0) - 156543.03) < 1


def test_clamping():
    tile = latlon_to_tile(89, 179.9, 5)
    assert tile["x"] == 31 and tile["y"] == 0


def test_cli(capsys):
    assert main(["latlon", "0,0", "--zoom", "10", "--json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload == {"x": 512, "y": 512, "z": 10, "quadkey": "3000000000"}
