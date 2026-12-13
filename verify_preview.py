"""Audit preview geometry and derive pixel heights. Requires Python 3.10+ and Pillow."""
import argparse
import csv
import io
import json
from collections import Counter
from pathlib import Path

from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "dataset"
TABLE = DATA / "reference_measurements.csv"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_view(view, scene):
    with Image.open(DATA / view / (scene + ".png")) as im:
        require(im.format == "PNG" and im.size == (1080, 918), scene)
        rgb = im.convert("RGB")
    r, g, b = rgb.split()
    grey = not (ImageChops.difference(r, g).getbbox() or ImageChops.difference(r, b).getbbox())
    require(grey == (view == "grayscale"), f"{scene} incorrect colour mode in {view}")
    return rgb


def measure():
    ids = {f"preview-{n:02d}" for n in range(1, 21)}
    for folder, ext in (("rgb", "png"), ("grayscale", "png"), ("ground_truth", "json")):
        require({p.stem for p in (DATA / folder).glob("*." + ext)} == ids, folder)
    rows = []
    themes, counts = Counter(), Counter()
    for scene in sorted(ids):
        d = json.loads((DATA / "ground_truth" / (scene + ".json")).read_bytes())
        require(d["scene"] == scene and (d["width"], d["height"]) == (1080, 918), scene)
        themes[d["theme"]] += 1
        images = [read_view(view, scene).load() for view in ("rgb", "grayscale")]
        require(len(d["bands"]) == len({b["id"] for b in d["bands"]}) == 12, scene)
        for band in d["bands"]:
            tag = scene + "/" + band["id"]
            x0, y0, x1, y1 = band["initial_crop"]
            require(0 <= x0 < x1 <= 1080 and 0 <= y0 < y1 <= 918, tag)
            traces = {t["role"]: t["points"] for t in band["traces"]}
            require(len(band["traces"]) == 2 and set(traces) == {"baseline", "current"}, tag)
            observed = {}
            for role, pts in traces.items():
                require(all(a[0] < b[0] for a, b in zip(pts, pts[1:])), tag)
                observed[role] = {}
                for x, y, flag in pts:
                    require(flag in {"visible", "faint", "missing", "clipped"}, tag)
                    counts[flag] += 1
                    if flag in {"visible", "faint"}:
                        require(0 <= x < 1080 and 0 <= y < 918, tag)
                        observed[role][x] = y
                    if flag == "visible":
                        # Preview-specific foreground sanity check, independent of trace ownership.
                        require(all(max(img[x, y]) >= 90 for img in images), f"{tag} dark point {x},{y}")
            a, b = observed["baseline"], observed["current"]
            xs = sorted(a.keys() & b.keys())
            require(len(xs) >= 2, tag)
            delta = [a[x] - b[x] for x in xs]
            reversed_order = int(min(delta) < 0 < max(delta))
            for role, xy in observed.items():
                top, bottom = min(xy.values()), max(xy.values())
                outside = sum(not (x0 <= x < x1 and y0 <= y < y1) for x, y in xy.items())
                rows.append(dict(scene=scene, theme=d["theme"], band=band["id"], muscle=band["label"],
                                 role=role, observed_points=len(xy), outside_initial_crop=outside,
                                 order_reversal_in_pair=reversed_order,
                                 top_x=min(x for x in xy if xy[x] == top), top_y=top,
                                 bottom_x=min(x for x in xy if xy[x] == bottom), bottom_y=bottom,
                                 reference_height_px=bottom-top))
    require(themes == {k: 5 for k in ("separated", "polyphasic_overlap", "crop_boundary", "faint_or_missing")}, "themes")
    print(len(rows), "traces", dict(counts))
    for theme in themes:
        sub = [r for r in rows if r["theme"] == theme]
        outside = [r for r in sub if r["outside_initial_crop"]]
        print(theme, sum(r["order_reversal_in_pair"] for r in sub)//2, "pairs reversing order;",
              len(outside), "traces extending outside crops in", sorted({r["scene"] for r in outside}))
    out = io.StringIO()
    w = csv.DictWriter(out, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return out.getvalue()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Regenerate the reference CSV")
    table = measure()
    if parser.parse_args().write:
        TABLE.write_bytes(table.encode())
    else:
        require(TABLE.read_text(encoding="utf-8") == table, "CSV differs from the reference coordinates")
        print("Reference CSV verified.")
