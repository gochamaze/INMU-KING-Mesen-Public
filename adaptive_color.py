"""Palette classification for RGB video. No timestamps, asset files or object labels."""
import numpy as np
from PIL import Image


class PaletteSelector:
    """Return one index per cell: warm, blue, neutral, teal (0..3).

    Supply RGB uint8 frames in display order. Create a fresh instance per clip.
    Use evidence() and select() separately for custom palette profiles.
    """

    def __init__(self, grid=(16, 15), threshold=.32, hold=.13):
        self.grid = grid
        self.threshold = threshold
        self.hold = hold
        self.previous = None

    def evidence(self, rgb):
        w, h = self.grid
        im = Image.fromarray(rgb).resize((w*16, h*16), Image.Resampling.BILINEAR)
        x = np.asarray(im, dtype=np.float32).reshape(h, 16, w, 16, 3)
        r, g, b = x.transpose(4, 0, 1, 2, 3)
        peak = np.maximum(np.maximum(r, g), b)

        def ramp(z):
            return z.clip(0, 1)

        # Suppress near-black noise and reflected light on pale surfaces.
        strength = ramp((peak-21)/24)
        warm = ramp((r-b-12-.13*peak)/22)*ramp((r-g-6)/13)
        blue = ramp((b-r-10-.15*peak-.19*np.maximum(peak-110, 0))/21)*ramp((b-g-6)/12)
        teal = ramp((np.minimum(g, b)-r-12-.12*peak)/20)*(1-blue)
        votes = np.stack([warm, blue, teal], -1)*strength[..., None]
        return votes.mean((1, 3)), x.mean((1, 3))

    def select(self, votes, means):
        scores = np.insert(votes, 2, self.threshold, axis=-1)
        if self.previous is not None:
            last, labels = self.previous
            delta = np.abs(means-last).mean(-1)
            if delta.mean() < 29:
                stable = (1-delta/24).clip(0, 1)
                scores += self.hold*stable[..., None]*(labels[..., None] == np.arange(4))
        result = scores.argmax(-1).astype(np.uint8)
        self.previous = means.copy(), result.copy()
        return result

    def __call__(self, rgb):
        return self.select(*self.evidence(rgb))
