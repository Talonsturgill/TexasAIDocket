"""2.5D scenes for deck_reel.py: a plate split into depth layers that move at their own rates.

The daily film's look (TexasAIDispatch video-engine, Remotion + three.js) stages flat drawings at
different depths and moves a camera through them. deck_reel.py pushes one flat plate. This module
swaps deck_reel's Scene for one that, when a scene ships depth layers, parallaxes them: far layers
barely move, near layers grow and drift more, so a still drawing reads as a space. A scene with no
layers renders exactly as deck_reel always has (the parent class does the work), so nothing changes
for the existing lanes.

How a scene ships layers. Beside `scene-NN-plate.png`, a `scene-NN-plate.layers.json`:
    {"layers": [{"file": "scene-01-sky.png", "depth": 0.0},
                {"file": "scene-01-mesa.png", "depth": 0.45},
                {"file": "scene-01-towers.png", "depth": 1.0}],
     "drift": 1}
Files are RGBA at the plate's size, far to near. depth 0 is the horizon, 1 the nearest object.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from PIL import Image

import deck_reel

_Base = deck_reel.Scene


def layers_for(art: Image.Image) -> dict | None:
    name = getattr(art, "filename", "") or ""
    if not name:
        return None
    side = Path(name).with_suffix(".layers.json")
    if not side.is_file():
        return None
    spec = json.loads(side.read_text())
    out = []
    for L in spec.get("layers", []):
        im = Image.open(side.parent / L["file"]).convert("RGBA")
        out.append((im, float(L.get("depth", 0.5))))
    return {"layers": out, "drift": float(spec.get("drift", 1))} if out else None


class Scene25D(_Base):
    def __init__(self, art: Image.Image, plate: bool, words, hold: float):
        spec = layers_for(art) if plate else None
        super().__init__(art, plate, words, hold)
        self.layers = None
        if spec:
            self.drift = spec["drift"]
            self.layers = []
            cw, ch = self.base.size            # the parent's plate size, so its push and fade ramp fit
            for im, depth in spec["layers"]:
                k = 1.04 + 0.10 * depth            # near layers start bigger, room to move
                base = im.resize((int(cw * k), int(cw * k * im.height / im.width)), Image.LANCZOS)
                self.layers.append((base, depth))

    def frame(self, t: float, first: bool) -> np.ndarray:
        if not self.layers:
            return super().frame(t, first)
        FADE = deck_reel.FADE
        p = deck_reel.ease(t / (self.hold + FADE))
        cw, ch = self.base.size
        canvas = Image.new("RGBA", (cw, ch), (0, 0, 0, 255))
        for base, depth in self.layers:
            s = 1.0 + (0.01 + 0.08 * depth) * p                      # dolly in, near grows more
            lw, lh = int(base.width * s), int(base.height * s)
            im = base.resize((lw, lh), Image.BILINEAR)
            dx = int(self.drift * (6 + 40 * depth) * (p - 0.5))      # lateral parallax
            dy = int(-(3 + 18 * depth) * p)                          # slight crane up
            canvas.paste(im, ((cw - lw) // 2 + dx, (ch - lh) // 2 + dy), im)
        saved = self.base
        self.base = canvas.convert("RGB")   # the parent pushes this composed plate and sets the words
        try:
            return super().frame(t, first)
        finally:
            self.base = saved


def install() -> None:
    """Make deck_reel.build use 2.5D scenes. Scenes without layers render as before."""
    deck_reel.Scene = Scene25D
