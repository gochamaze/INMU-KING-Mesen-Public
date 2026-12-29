"""Tile fitting and attribute packing for a caller-supplied NES pattern bank."""
import numpy as np
from scipy.ndimage import uniform_filter


def patterns(bank):
    if len(bank) != 4096:
        raise ValueError("Expected one 4096-byte CHR bank")
    planes = np.unpackbits(np.frombuffer(bank, 'u1').reshape(256, 2, 8, 1), axis=3)
    return planes[:, 0] + 2 * planes[:, 1]


def attr(page):
    y, x = np.mgrid[:15, :16]
    return page[960 + y//2*8 + x//2] >> (4*(y%2) + 2*(x%2)) & 3


def pack(page, labels):
    if labels.shape != (15, 16) or labels.dtype.kind not in 'iu' or labels.min() < 0 or labels.max() > 3:
        raise ValueError("Expected 15 by 16 palette indices in [0,3]")
    result = page.copy()
    for y in range(2):
        for x in range(2):
            shift = 4*y + 2*x
            dst = result[960:].reshape(8, 8)[:8-y]
            dst[:] = (dst & (255 - (3 << shift))) | (labels[y::2, x::2] << shift)
    return result


def _features(y):
    small = y.reshape(-1,4,2,4,2).mean((2,4)).reshape(-1,16)
    coarse = y.reshape(-1,2,4,2,4).mean((2,4)).reshape(-1,4)
    return np.hstack([small, coarse*2, (small-small.mean(1,keepdims=True))*.95,
                      y.reshape(-1,64)*.28]).astype('f')


def _lum(x):
    return x @ np.array([.299,.587,.114], dtype='f')


class TileEncoder:
    """Fit 960 cells. The caller selects palettes and resets history on cuts."""
    def __init__(self, bank, neutral_rgb):
        self.tiles = patterns(bank)
        self.db = _features(_lum(np.asarray(neutral_rgb, 'u1')[self.tiles]))
        self.norm = (self.db**2).sum(1)

    def encode(self, rgb, labels, previous=None, template=None, emphasis=None):
        if rgb.shape != (240,256,3):
            raise ValueError("Expected 240 by 256 RGB pixels")
        out = pack(np.zeros(1024,'u1') if template is None else template, labels)
        y = _lum(rgb.astype('f'))
        local = uniform_filter(y,17)
        lift = 0 if emphasis is None else np.repeat(np.repeat(emphasis,16,0),16,1)*np.minimum(y*.5,19)
        goal = np.clip(y + np.clip((y-local)*.51,-36,36) + np.minimum(y*.27,12) + lift,0,231)
        values = _features(goal.reshape(30,8,32,8).transpose(0,2,1,3).reshape(-1,64))
        cost = (self.norm - 2*values @ self.db.T)/32
        if previous is not None:
            cost[np.arange(960),previous[:960]] -= 240
        out[:960] = cost.argmin(1)
        return out
