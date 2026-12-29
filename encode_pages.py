"""Convert a pre-sampled RGB stream to nametable pages with external patterns."""
import argparse
from pathlib import Path
import numpy as np
from PIL import Image
from adaptive_color import PaletteSelector
from tile_codec import TileEncoder


def pages(frames, bank, neutral, cut=29):
    selector = PaletteSelector()
    encoder = TileEncoder(bank, neutral)
    previous = last = None
    for frame in frames:
        rgb = np.array(Image.fromarray(frame).resize((256,240),Image.Resampling.BILINEAR))
        sample = rgb[::6,::6].astype('f')
        if last is not None and np.abs(sample-last).mean() >= cut:
            selector = PaletteSelector()
            previous = None
        last = sample
        previous = encoder.encode(rgb, selector(frame), previous)
        yield previous.copy()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('frames', type=Path, help='uint8 RGB array, shape (N,H,W,3), .npy')
    parser.add_argument('bank', type=Path, help='4096-byte CHR bank')
    parser.add_argument('output', type=Path)
    parser.add_argument('--levels', type=int, nargs=4, default=[0,223,173,79])
    args = parser.parse_args()
    frames = np.load(args.frames, mmap_mode='r', allow_pickle=False)
    bank = args.bank.read_bytes()
    if len(bank)!=4096 or min(args.levels)<0 or max(args.levels)>255:
        parser.error('Check bank length and brightness levels (0..255)')
    if frames.dtype != np.uint8 or frames.ndim!=4 or frames.shape[-1]!=3 or not all(frames.shape):
        parser.error('Expected nonempty uint8 RGB frames')
    neutral = np.repeat(np.array(args.levels)[:,None],3,axis=1)
    with args.output.open('xb') as out:
        for page in pages(frames,bank,neutral):
            out.write(page.tobytes())


if __name__ == '__main__':
    main()
