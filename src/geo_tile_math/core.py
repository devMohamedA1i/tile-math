"""Slippy-map Web Mercator tile math and Bing quadkeys."""

from __future__ import annotations

import math

MAX_LATITUDE = 85.05112878


def _clamp_lat(lat):
    return max(-MAX_LATITUDE, min(MAX_LATITUDE, float(lat)))


def latlon_to_tile(lat, lon, zoom):
    zoom = int(zoom)
    n = 2**zoom
    lat_rad = math.radians(_clamp_lat(lat))
    x = int((float(lon) + 180) / 360 * n)
    y = int((1 - math.log(math.tan(lat_rad) + 1 / math.cos(lat_rad)) / math.pi) / 2 * n)
    return {"x": max(0, min(n - 1, x)), "y": max(0, min(n - 1, y)), "z": zoom}


def tile_to_latlon(x, y, zoom):
    n = 2 ** int(zoom)
    lon = x / n * 360 - 180
    lat_rad = math.atan(math.sinh(math.pi * (1 - 2 * y / n)))
    return {"lat": math.degrees(lat_rad), "lon": lon}


def tile_bbox(x, y, zoom):
    nw = tile_to_latlon(x, y, zoom)
    se = tile_to_latlon(x + 1, y + 1, zoom)
    return {
        "min_lat": se["lat"],
        "min_lon": nw["lon"],
        "max_lat": nw["lat"],
        "max_lon": se["lon"],
        "north": nw["lat"],
        "south": se["lat"],
        "west": nw["lon"],
        "east": se["lon"],
    }


def tile_center(x, y, zoom):
    bbox = tile_bbox(x, y, zoom)
    return {
        "lat": (bbox["min_lat"] + bbox["max_lat"]) / 2,
        "lon": (bbox["min_lon"] + bbox["max_lon"]) / 2,
    }


def parent_tile(x, y, zoom):
    if zoom <= 0:
        raise ValueError("zoom 0 has no parent")
    return {"x": int(x) // 2, "y": int(y) // 2, "z": int(zoom) - 1}


def child_tiles(x, y, zoom):
    return [
        {"x": int(x) * 2 + dx, "y": int(y) * 2 + dy, "z": int(zoom) + 1}
        for dy in (0, 1)
        for dx in (0, 1)
    ]


def tile_at_zoom(lat, lon, from_zoom, to_zoom):
    tile = latlon_to_tile(lat, lon, from_zoom)
    x, y, z = tile["x"], tile["y"], tile["z"]
    while z < to_zoom:
        x, y, z = x * 2, y * 2, z + 1
    while z > to_zoom:
        x, y, z = x // 2, y // 2, z - 1
    return {"x": x, "y": y, "z": int(to_zoom)}


def ground_resolution_m(lat, zoom, tile_size=256):
    return (
        math.cos(math.radians(_clamp_lat(lat)))
        * 2
        * math.pi
        * 6378137
        / (tile_size * 2 ** int(zoom))
    )


def quadkey(x, y, zoom):
    out = []
    for i in range(int(zoom), 0, -1):
        digit = 0
        mask = 1 << (i - 1)
        if x & mask:
            digit += 1
        if y & mask:
            digit += 2
        out.append(str(digit))
    return "".join(out)


def quadkey_to_tile(key):
    x = y = 0
    zoom = len(str(key))
    for level, ch in enumerate(str(key)):
        mask = 1 << (zoom - level - 1)
        digit = int(ch)
        if digit & 1:
            x |= mask
        if digit & 2:
            y |= mask
    return {"x": x, "y": y, "z": zoom}
