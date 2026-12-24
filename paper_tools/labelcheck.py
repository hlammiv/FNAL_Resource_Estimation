"""Check that no label of a cartoon figure overlaps a line, a shape or another label.

`check(fig)` draws the figure, takes the extent of every text in display coordinates and tests
it against every other text, every line and marker, and every patch of the figure, and against
the canvas and the sides of its own panel. It raises
SystemExit with the list of collisions, so a figure script that calls it before saving fails
the build when a label overruns (card MD1223-52, 2026-12-23).

Artists that a label is meant to sit on (a shaded background, a box that holds its own text)
are tagged with `artist.set_gid(labelcheck.UNDER)` and skipped. Text extents are the layout
boxes of matplotlib, which include the font's ascent and descent, so the test is on the safe
side by about a point above and below each label.
"""

import os

import numpy as np
from matplotlib import colors as mcolors
from matplotlib.patches import FancyArrowPatch
from matplotlib.path import Path
from matplotlib.transforms import Bbox

UNDER = "under-label"


def _visible(color):
    try:
        return mcolors.to_rgba(color)[3] > 0
    except ValueError:
        return True


def _texts(fig, renderer):
    """(text, extent, panel extent or None) for every label of the figure."""
    found = []
    for holder in [fig] + list(fig.axes):
        panel = None if holder is fig else holder.get_window_extent(renderer)
        for t in holder.texts:
            if t.get_visible() and t.get_text().strip():
                found.append((t, t.get_window_extent(renderer), panel))
    return found


def _pad(bb, px):
    return Bbox.from_extents(bb.x0 - px, bb.y0 - px, bb.x1 + px, bb.y1 + px)


def _obstacles(fig):
    """(name, kind, geometry, half-width in points) for every drawn line, marker set and patch."""
    out = []
    for ax in fig.axes:
        for ln in ax.lines:
            if not ln.get_visible() or ln.get_gid() == UNDER:
                continue
            xy = ln.get_transform().transform(ln.get_xydata())
            if ln.get_linestyle() not in ("None", "none", "", " ") and _visible(ln.get_color()) and len(xy) > 1:
                out.append(("line", "open", [xy], 0.5 * ln.get_linewidth()))
            if ln.get_marker() not in ("None", "none", "", " ", None) and _visible(ln.get_markerfacecolor()):
                out.append(("marker", "points", xy, 0.5 * ln.get_markersize()))
        for p in ax.patches:
            if not p.get_visible() or p.get_gid() == UNDER:
                continue
            path = p.get_transform().transform_path(p.get_path())
            filled = (not isinstance(p, FancyArrowPatch)) and _visible(p.get_facecolor())
            if not filled and not _visible(p.get_edgecolor()):
                continue
            out.append((type(p).__name__, "filled" if filled else "open", _polygons(path), 0.5 * p.get_linewidth()))
        for c in ax.collections:
            if not c.get_visible() or c.get_gid() == UNDER:
                continue
            for path in c.get_paths():
                out.append((type(c).__name__, "filled", _polygons(c.get_transform().transform_path(path)), 0.0))
    return out


def _polygons(path):
    """The path as polylines in display coordinates, curves flattened, subpaths kept apart."""
    return [np.asarray(poly) for poly in path.to_polygons(closed_only=False) if len(poly) > 1]


def _hits(bb, kind, geom):
    if kind == "points":
        dx = np.maximum(np.maximum(bb.x0 - geom[:, 0], geom[:, 0] - bb.x1), 0.0)
        dy = np.maximum(np.maximum(bb.y0 - geom[:, 1], geom[:, 1] - bb.y1), 0.0)
        return bool(np.any(np.hypot(dx, dy) <= 0.0))
    centre = (0.5 * (bb.x0 + bb.x1), 0.5 * (bb.y0 + bb.y1))
    for poly in geom:
        outline = Path(poly)
        if outline.intersects_bbox(bb, filled=False):
            return True
        if kind == "filled" and len(poly) > 2 and outline.contains_point(centre):
            return True
    return False


def collisions(fig, gap_pt=1.0, text_gap_pt=0.6, side_pt=2.0):
    """List of readable collision records. gap_pt is the clear distance kept between a label
    and a line or shape, text_gap_pt the one kept between two labels, side_pt how far a label
    may reach past the left or right side of its own panel."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    px = fig.dpi / 72.0
    texts = _texts(fig, renderer)
    bad = []
    canvas = Bbox.from_extents(0, 0, *fig.canvas.get_width_height())
    for t, bb, panel in texts:
        if bb.x0 < canvas.x0 or bb.y0 < canvas.y0 or bb.x1 > canvas.x1 or bb.y1 > canvas.y1:
            bad.append(f"{t.get_text()!r} runs off the canvas")
        elif panel is not None and (bb.x0 < panel.x0 - side_pt * px or bb.x1 > panel.x1 + side_pt * px):
            bad.append(f"{t.get_text()!r} runs past the side of its panel")
    for i, (t, bb, _) in enumerate(texts):
        for u, cc, _ in texts[i + 1:]:
            if _pad(bb, 0.5 * text_gap_pt * px).overlaps(_pad(cc, 0.5 * text_gap_pt * px)):
                bad.append(f"{t.get_text()!r} overlaps label {u.get_text()!r}")
    for name, kind, geom, half in _obstacles(fig):
        for t, bb, _ in texts:
            if t.get_gid() == UNDER:
                continue
            if _hits(_pad(bb, (gap_pt + half) * px), kind, geom):
                where = geom.mean(axis=0) if kind == "points" else np.vstack(geom).mean(axis=0)
                bad.append(f"{t.get_text()!r} touches a {name} near "
                           f"({where[0] / fig.dpi:.2f}, {where[1] / fig.dpi:.2f}) in")
    return bad


def check(fig, **kw):
    """Fail on any collision. LABELCHECK=warn in the environment prints the list and goes on,
    for looking at a draft that does not pass yet."""
    bad = collisions(fig, **kw)
    if bad:
        report = "label check failed:\n  " + "\n  ".join(bad)
        if os.environ.get("LABELCHECK") == "warn":
            print(report)
            return False
        raise SystemExit(report)
    return True
