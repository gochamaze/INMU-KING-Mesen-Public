"""Synthetic controls for the palette selector. Run with python test_color.py."""
import numpy as np
from adaptive_color import PaletteSelector


def run():
    for h, w in [(180, 320), (240, 256), (479, 359)]:
        selector = PaletteSelector()
        gray = np.linspace(0, 255, w, dtype=np.uint8)
        gradient = np.broadcast_to(gray[None, :, None], (h, w, 3))
        assert (selector(gradient) == 2).all()
        frame = np.empty((h, w, 3), dtype=np.uint8)
        for rgb, expected in [((18, 56, 163), 1), ((190, 120, 73), 0),
                              ((180, 171, 160), 2), ((12, 152, 160), 3)]:
            frame[:] = rgb
            assert (selector(frame) == expected).all()
        frame[:] = 140
        frame[:, :w//2] = [23, 53, 157]
        first = selector(frame)
        second = selector(frame[:, ::-1].copy())
        assert (first[:, :7] == 1).all() and (second[:, :7] == 2).all()
        assert (first[:, 9:] == 2).all() and (second[:, 9:] == 1).all()
        frame[:] = 180
        frame[::8] = [15, 51, 164]
        assert (selector(frame) == 2).all()
    print("PASS: gradients, solid colors, moving boundary and sparse stripes")


if __name__ == "__main__":
    run()
