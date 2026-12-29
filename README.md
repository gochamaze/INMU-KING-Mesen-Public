# INMU KING · Controller-driven playback in Mesen

How much video and audio can two NES controller ports carry? In this experiment, Super Mario Bros. runs in Mesen 2.1.1. After the opening game sequence, the two emulated ports carry audio samples, tile data and display controls. The player uses the game's existing graphical patterns to draw the pictures.

**The complete run has been observed in Mesen only. Physical playback remains unverified.** The [hardware notes](HARDWARE.md) describe the timing constraints, comparison points and reference hashes.

## Replay data

[Download the complete two-port input stream](https://raw.githubusercontent.com/gochamaze/INMU-KING-Mesen-Public/main/round129.bin) · [Format, reset and verification](HARDWARE.md#reading-round129bin)

The same input drives both recordings. No source MV is needed. The file contains encoded audio and picture data, including the ending. A compatible two-port replay device or emulator adapter must advance on controller latches within frames. Physical replay is unverified. Playback includes flashes and loud audio.

## Recordings

| Edition | Title | Image |
|---|---|---|
| Round 129 | [\[TAS\] NES Super Mario Bros. "ACE showcase" - INMU KING](https://youtu.be/EpcKoq1JC2s) | 1280 × 960 |
| Round 132 | [\[TAS\] NES Super Mario Bros. "ACE showcase" - INMU KING (CPU, RAM & Input Visualization)](https://youtu.be/jSzqpd-fk9Q) | 1280 × 800 |

Both recordings use the same 19,380-frame run. The second adds visualizations derived from execution logs in postproduction. Both contain static and flashing images.

## Documentation

- [Methods](METHODS.md) covers image encoding, timing and the instruments.
- [Results](RESULTS.md) distinguishes the measurements from the limitations of screenshot capture.
- [Sources and acknowledgments](SOURCES.md) identifies the music, video, game and opening TAS.

## What runs here

The Python examples implement the general tile encoder and palette selector. Their synthetic tests run without a ROM, video or emulator. The repository includes the input stream. It omits the game ROM, source MV, production Lua and production pipeline. The opening FM2 alone cannot replay the recording.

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
