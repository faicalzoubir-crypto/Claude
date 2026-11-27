#!/usr/bin/env python3
"""Map geometry + relief images for the MA-INDAR film.

  python3 -I tools/build_map.py <geo-dir>

<geo-dir> holds the downloaded sources (not committed):
  gb-MAR-ADM1.geojson  geoBoundaries gbOpen MAR ADM1 (12 regions; OpenStreetMap via Wambacher, ODbL)
  gb-MAR-ADM2.geojson  geoBoundaries gbOpen MAR ADM2 (75 provinces / prefectures; same source)
                       https://media.githubusercontent.com/media/wmgeolab/geoBoundaries/main/releaseData/gbOpen/MAR/ADM{1,2}/geoBoundaries-MAR-ADM{1,2}.geojson
  sidi-aayad.geojson   commune Sidi Aayad, OpenStreetMap relation 2827130 (via Nominatim)
  ne10.geojson         Natural Earth 10m admin-0 (neighbouring countries only, for context)

The national territory is the union of the 12 regions: one shape, Sahara included, with no line
between north and south. Relief: AWS Terrain Tiles (terrarium, s3.amazonaws.com/elevation-tiles-prod),
shaded here into multiply maps (white = no change), clipped to the country in the SVG.

Writes assets/map/geo.js (window.GEO) and assets/map/relief-*.jpg.

Coordinates: Web Mercator pixels at zoom Z (256 px tiles), shifted so (X0, Y0) is the origin. The
relief tiles use the same projection, so they drop in as plain rectangles.
"""
import io
import json
import math
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import shapely
from PIL import Image
from shapely.geometry import box, mapping, shape
from shapely.ops import unary_union

ROOT = Path(__file__).resolve().parent.parent
SRC = Path(sys.argv[1])
OUT = ROOT / "assets/map"
OUT.mkdir(parents=True, exist_ok=True)
TILE_CACHE = Path.home() / ".cache/hyperframes/terrarium"
TILE_CACHE.mkdir(parents=True, exist_ok=True)

Z = 6
WORLD = 256 * 2**Z


def wx(lon):
    return (lon + 180) / 360 * WORLD


def wy(lat):
    s = math.sin(math.radians(lat))
    return (0.5 - math.log((1 + s) / (1 - s)) / (4 * math.pi)) * WORLD


X0, Y0 = wx(-18.5), wy(36.5)


def proj(geom):
    def f(c):
        lon, lat = c[:, 0], c[:, 1]
        s = np.sin(np.radians(lat))
        x = (lon + 180) / 360 * WORLD - X0
        y = (0.5 - np.log((1 + s) / (1 - s)) / (4 * np.pi)) * WORLD - Y0
        return np.column_stack([x, y])

    return shapely.transform(geom, f)


def P(lon, lat):
    return [round(wx(lon) - X0, 3), round(wy(lat) - Y0, 3)]


def fmt(coords, nd):
    return " L".join(f"{x:.{nd}f},{y:.{nd}f}" for x, y in coords)


def path(geom, nd=2):
    if geom.is_empty:
        return ""
    t = geom.geom_type
    if t == "Polygon":
        return " ".join("M" + fmt(r.coords, nd) + "Z" for r in [geom.exterior, *geom.interiors])
    if t in ("LineString", "LinearRing"):
        return "M" + fmt(geom.coords, nd)
    if hasattr(geom, "geoms"):
        return " ".join(path(g, nd) for g in geom.geoms)
    return ""


def load(name):
    return json.loads((SRC / name).read_text())["features"]


# ---- regions ----------------------------------------------------------------------------------
REGION_AR = {
    "Tangier-Tetouan-Al Hoceima": "طنجة-تطوان-الحسيمة",
    "Oriental": "الشرق",
    "Fez-Meknes": "فاس-مكناس",
    "Rabat-Salé-Kenitra": "الرباط-سلا-القنيطرة",
    "Béni Mellal-Khénifra": "بني ملال-خنيفرة",
    "Casablanca-Settat": "الدار البيضاء-سطات",
    "Marrakech-Safi": "مراكش-آسفي",
    "Drâa-Tafilalet": "درعة-تافيلالت",
    "Souss-Massa": "سوس-ماسة",
    "Guelmim-Oued Noun": "كلميم-واد نون",
    "Laâyoune-Sakia El Hamra": "العيون-الساقية الحمراء",
    "Dakhla-Oued Ed-Dahab": "الداخلة-وادي الذهب",
}
regions = {f["properties"]["shapeName"]: shape(f["geometry"]).buffer(0) for f in load("gb-MAR-ADM1.geojson")}
assert set(regions) == set(REGION_AR), set(regions) ^ set(REGION_AR)
nation = unary_union(list(regions.values()))
if nation.geom_type == "MultiPolygon":  # keep the mainland; report what is dropped
    parts = sorted(nation.geoms, key=lambda g: -g.area)
    print("dropped parts:", [round(g.area, 6) for g in parts[1:]], file=sys.stderr)
    nation = parts[0]
assert not nation.interiors, "the union of the regions must have no holes"

# ---- provinces --------------------------------------------------------------------------------
prov = {}
for f in load("gb-MAR-ADM2.geojson"):
    g = shape(f["geometry"]).buffer(0)
    prov[f["properties"]["shapeName"]] = g
# Oued Ed-Dahab is broken in the source (stray fragments all over the country):
# rebuild it as its region minus Aousserd, the region's other province.
od = [k for k in prov if k.startswith("Oued Ed-Dahab")][0]
aous = [k for k in prov if "Aousserd" in k][0]
prov[od] = regions["Dakhla-Oued Ed-Dahab"].difference(prov[aous]).buffer(0)


def region_of(g):
    p = g.representative_point()
    return next(r for r, rg in regions.items() if rg.contains(p))


prov_region = {k: region_of(g) for k, g in prov.items()}
for r, rg in regions.items():
    u = unary_union([g for k, g in prov.items() if prov_region[k] == r])
    gap = rg.symmetric_difference(u).area / rg.area
    n = sum(1 for k in prov if prov_region[k] == r)
    print(f"{r:28s} {n:2d} provinces, mismatch {gap * 100:.2f}%", file=sys.stderr)
print(f"{len(prov)} provinces", file=sys.stderr)

midelt = prov[[k for k in prov if "Midelt" in k][0]]
sidi = shape(json.loads((SRC / "sidi-aayad.geojson").read_text())["geometry"]).buffer(0)
inside = sidi.intersection(midelt).area / sidi.area
print(f"Sidi Aayad inside Midelt: {inside * 100:.1f}%", file=sys.stderr)
draa = regions["Drâa-Tafilalet"]

# ---- lines ------------------------------------------------------------------------------------
edge = nation.boundary.buffer(0.004)
region_lines = unary_union([g.boundary for g in regions.values()]).difference(edge)
prov_lines = unary_union([g.boundary for g in prov.values()]).difference(edge)
region_lines_only = region_lines
prov_lines = prov_lines.difference(region_lines.buffer(0.004))  # province lines that are not region lines

# ---- neighbours (context only) ----------------------------------------------------------------
ne = {f["properties"]["ADMIN"]: shape(f["geometry"]) for f in load("ne10.geojson")}
clip = box(-30, 14, 12, 45)
neigh = []
for name in ["Spain", "Portugal", "Algeria", "Mauritania", "Mali", "Gibraltar", "Tunisia", "Senegal", "France", "Italy", "Western Sahara"]:
    if name not in ne:
        continue
    g = ne[name].intersection(clip)
    if name == "Western Sahara":
        continue  # part of the national territory here
    # stretch a little towards Morocco so no sliver of sea shows along the land borders
    g = g.buffer(0.03).difference(nation)
    if not g.is_empty:
        neigh.append(g)
neigh = unary_union(neigh)


# ---- relief -----------------------------------------------------------------------------------
def tile(z, x, y):
    p = TILE_CACHE / f"{z}-{x}-{y}.png"
    if not p.exists():
        url = f"https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png"
        p.write_bytes(urllib.request.urlopen(url, timeout=60).read())
    a = np.asarray(Image.open(p).convert("RGB"), dtype=np.float64)
    return a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768


def relief(name, z, lon0, lat0, lon1, lat1, strength):
    n = 2**z
    tx0, tx1 = int((lon0 + 180) / 360 * n), int((lon1 + 180) / 360 * n)
    ty0 = int(wy(lat1) / WORLD * n)
    ty1 = int(wy(lat0) / WORLD * n)
    jobs = [(z, x, y) for y in range(ty0, ty1 + 1) for x in range(tx0, tx1 + 1)]
    with ThreadPoolExecutor(8) as ex:
        tiles = list(ex.map(lambda j: tile(*j), jobs))
    W, H = (tx1 - tx0 + 1) * 256, (ty1 - ty0 + 1) * 256
    dem = np.zeros((H, W))
    for (z_, x, y), t in zip(jobs, tiles):
        dem[(y - ty0) * 256:(y - ty0 + 1) * 256, (x - tx0) * 256:(x - tx0 + 1) * 256] = t
    dem = np.maximum(dem, 0)
    lat_c = (lat0 + lat1) / 2
    mpp = 156543.03 * math.cos(math.radians(lat_c)) / n  # metres per pixel
    gy, gx = np.gradient(dem, mpp)
    ex = 2.2  # vertical exaggeration
    slope = np.arctan(ex * np.hypot(gx, gy))
    aspect = np.arctan2(-gx, gy)
    az, alt = math.radians(315), math.radians(42)
    shade = np.sin(alt) * np.cos(slope) + np.cos(alt) * np.sin(slope) * np.cos(az - aspect)
    flat = math.sin(alt)
    d = shade - flat  # <0 shadow, >0 light
    # A multiply map (white = no change): warm umber shadows on the slopes away from the light,
    # and a faint warm tint with altitude so the high Atlas reads as high ground.
    dark = np.array([110, 92, 70], dtype=np.float64) / 255
    sh = (np.clip(-d * 1.7, 0, 1) ** 0.85) * 0.70 * strength
    tint = np.clip((dem - 700) / 2500, 0, 1) * 0.16 * strength
    warm = np.array([214, 190, 160], dtype=np.float64) / 255
    mul = 1 - sh[..., None] * (1 - dark)
    mul = mul * (1 - tint[..., None] * (1 - warm))
    img = Image.fromarray(np.clip(mul * 255, 0, 255).astype(np.uint8), "RGB")
    img.save(OUT / f"relief-{name}.jpg", "JPEG", quality=84, optimize=True)
    # placement in map units
    x0 = tx0 * 256 * 2 ** (Z - z) - X0
    y0 = ty0 * 256 * 2 ** (Z - z) - Y0
    sc = 2 ** (Z - z)
    print(f"relief {name}: z{z} {len(jobs)} tiles -> {W}x{H}px", file=sys.stderr)
    return {"href": f"assets/map/relief-{name}.jpg", "x": round(x0, 3), "y": round(y0, 3), "w": round(W * sc, 3), "h": round(H * sc, 3)}


reliefs = {
    "country": relief("country", 7, -17.3, 20.6, -0.9, 36.0, 0.85),
    "region": relief("region", 9, -8.3, 29.2, -2.6, 33.6, 1.0),
    "midelt": relief("midelt", 10, -6.3, 31.6, -3.4, 33.4, 1.0),
    "commune": relief("commune", 12, -5.2, 31.95, -4.05, 32.7, 1.0),
}

# ---- write --------------------------------------------------------------------------------------
pn = proj(nation)
geo = {
    "Z": Z, "X0": round(X0, 3), "Y0": round(Y0, 3), "WORLD": WORLD,
    "bounds": {k: [round(v, 2) for v in proj(nation).bounds] for k in ["nation"]},
    "nation": path(pn.simplify(0.06), 2),
    "nationFine": path(pn.simplify(0.01), 3),
    "neighbours": path(proj(neigh).simplify(0.08), 1),
    "regions": [
        {
            "id": k, "ar": REGION_AR[k], "d": path(proj(g).simplify(0.05), 2),
            "c": [round(v, 2) for v in proj(g.representative_point()).coords[0]],
            "bbox": [round(v, 2) for v in proj(g).bounds],
        }
        for k, g in regions.items()
    ],
    "regionLines": path(proj(region_lines_only).simplify(0.04), 2),
    "provinceLines": path(proj(prov_lines).simplify(0.03), 2),
    "draa": {"d": path(proj(draa).simplify(0.01), 3), "bbox": [round(v, 2) for v in proj(draa).bounds]},
    "draaProvinceLines": path(proj(unary_union([prov[k].boundary for k in prov if prov_region[k] == "Drâa-Tafilalet"]).intersection(draa.buffer(-0.003))).simplify(0.006), 3),
    "midelt": {"d": path(proj(midelt).simplify(0.002), 3), "bbox": [round(v, 3) for v in proj(midelt).bounds],
               "c": [round(v, 3) for v in proj(midelt.representative_point()).coords[0]]},
    "sidi": {"d": path(proj(sidi), 4), "bbox": [round(v, 4) for v in proj(sidi).bounds],
             "c": [round(v, 4) for v in proj(sidi.centroid).coords[0]],
             "lonlat": [round(sidi.centroid.x, 4), round(sidi.centroid.y, 4)]},
    "points": {"midelt_city": P(-4.7344, 32.6852), "rabat": P(-6.8416, 34.0209)},
    "relief": reliefs,
}
(OUT / "geo.js").write_text("// generated by tools/build_map.py: do not edit by hand\nwindow.GEO = " + json.dumps(geo, ensure_ascii=False) + ";\n")
print(f"geo.js {(OUT / 'geo.js').stat().st_size // 1024} KB; nation bounds {geo['bounds']}", file=sys.stderr)
