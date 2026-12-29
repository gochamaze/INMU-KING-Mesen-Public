# INMU KING · Controller-driven playback in Mesen

How much video and audio can two NES controller ports carry? In this experiment, Super Mario Bros. runs in Mesen 2.1.1. After the opening game sequence, the two emulated ports carry audio samples, tile data and display controls. The player uses the game's existing graphical patterns to draw the pictures.

**The complete run has been observed in Mesen only. Physical playback remains unverified.** The [hardware notes](HARDWARE.md) describe the timing constraints, comparison points and reference hashes.

## Recordings

| Edition | Title | Image |
|---|---|---|
| Round 129 | An Experimental Study of Audio-Visual Playback via NES Controller Inputs \| INMU KING | 1280 × 960 |
| Round 132 | Visualization of NES Hardware Behavior During Controller-Driven Audio-Visual Playback \| INMU KING | 1280 × 800 |

Both recordings use the same 19,380-frame run. The second adds visualizations derived from execution logs in postproduction. Both contain static and flashing images.

## Documentation

- [Methods](METHODS.md) covers image encoding, timing and the instruments.
- [Results](RESULTS.md) distinguishes the measurements from the limitations of screenshot capture.
- [Sources and acknowledgments](SOURCES.md) identifies the music, video, game and opening TAS.

## What runs here

The Python examples implement the general tile encoder and palette selector. Their synthetic tests run without a ROM, video or emulator. This repository does not contain the complete playback program, controller stream, media, game assets or production pipeline. The opening TAS alone cannot replay the recording.

Tested with Python 3.14, NumPy 2.5.4, Pillow 12.3.0 and SciPy 1.18.1 on Windows. In a clean environment:

~~~powershell
python -m pip install -r requirements.txt
python test_color.py
python test_tiles.py
~~~

For other footage, supply a NumPy array of RGB frames (N × H × W × 3, uint8) in the desired display order and a planar bank of 256 tiles. Choose your sample rate before encoding. Each tile has two 8-byte planes.

~~~powershell
python encode_pages.py frames.npy bank.chr pages.nt --levels 0 223 173 79
~~~

The four values specify the brightness of pattern indices 0–3. Each 1,024-byte page contains 960 tile IDs and 64 attribute bytes. The general path uses the palette selector with no INMU KING timestamps. It resets temporal history on large image changes. It does not supply audio, player code, transport framing or a game. The four palette classes remain tuned for warm, blue, neutral and teal regions. Evaluate other footage separately.
