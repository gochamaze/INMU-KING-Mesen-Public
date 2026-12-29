# INMU KING · Controller-driven playback in Mesen

How much video and audio can two NES controller ports carry? In this experiment, Super Mario Bros. runs in Mesen 2.1.1. After the opening game sequence, the two emulated ports carry audio samples, tile data and display controls. The player uses the game's existing graphical patterns to draw the pictures.

**The complete run has been observed in Mesen only. Physical playback remains unverified.** The [hardware notes](HARDWARE.md) describe the timing constraints, comparison points and reference hashes.

**Extended ending · 5:23.67** — The lives screen now lasts 141 frames (2.35 s). The replay supplies 10,800 additional two-port records over 72 updates. The last 30 frames follow the final input. [Download the input file](https://raw.githubusercontent.com/gochamaze/INMU-KING-Mesen-Public/main/INMU-KING-Lives.r08) · [Verification](RESULTS.md)

If you have an earlier release, extract the new ZIP into a separate folder and use the new `play.lua`.

## Play in Mesen

**Flashing images and loud audio. Lower the volume before starting.** This resets the emulated console. Save any current progress first.

1. [Download the ZIP](https://github.com/gochamaze/INMU-KING-Mesen-Public/archive/refs/heads/main.zip) and extract it. Use [Mesen 2.1.1](https://github.com/SourMesen/Mesen2/releases/tag/2.1.1) and your own Super Mario Bros. (World) NES ROM. The [reference ROM hash](HARDWARE.md#reading-round129bin) includes the header.
2. **Windows** — Copy `play.lua` and `Play-Mesen.cmd` next to your Mesen.exe. Close Mesen and drag your ROM onto `Play-Mesen.cmd`. You can also double-click it if the ROM is beside it and named `Super Mario Bros. (World).nes`.
3. **Other platforms** — From the extracted folder, run the command below with the paths to your Mesen executable and ROM. The automated test used Windows.

~~~sh
/path/to/Mesen --doNotSaveSettings --nes.allowInvalidInput=true --nes.ramPowerOnState=AllZeros --nes.randomizeCpuPpuAlignment=false --nes.randomizeMapperPowerOnState=false --nes.consoleType=Nes001 --debug.scriptWindow.scriptTimeout=10 --debug.scriptWindow.autoStartScriptOnLoad=true "/path/to/Super Mario Bros. (World).nes" "$PWD/play.lua"
~~~

The standalone [play.lua](https://raw.githubusercontent.com/gochamaze/INMU-KING-Mesen-Public/main/play.lua) embeds the controller stream. It needs no Python, original music video, external sound, file access permission or separate input file. Use the Lua script window if loading it manually, with the settings above. Mesen's movie player cannot open the raw .bin or .r08. The run starts with normal gameplay for about 67 seconds, then switches to the audiovisual sequence. The visualization uses CPU, RAM and controller data recorded during emulation. Only the game screen appears in Mesen.

If the game continues normally past World 1-2, check that the script is running, verify the ROM hash and restart with the launcher. The script logs 4,809 records at frame 4,039 and 2,312,259 at frame 19,452. Stop the script before returning to normal play.

## Hardware and optional tools

[Download INMU-KING-Lives.r08](https://raw.githubusercontent.com/gochamaze/INMU-KING-Mesen-Public/main/INMU-KING-Lives.r08) · [Same bytes as round129.bin](round129.bin) · [TAStm32 and .r08](HARDWARE.md#tastm32) · [Reader source](reader.lua.in)

The ZIP includes both names for the same stream. Only one copy is needed. To rebuild `play.lua` with Python 3.8+, run `python build_replay.py INMU-KING-Lives.r08`. Without arguments the builder checks and reads `round129.bin`. The older `--r08` option still exports a copy as `round129.r08`.

The TAStm32 Python reader parsed the entire file without changing any bytes. Playback on a physical console remains unverified.

## YouTube recordings with the extended ending

| View | Title | Resolution |
|---|---|---|
| Game screen | [\[TAS\] NES Super Mario Bros. "ACE showcase" - INMU KING](https://youtu.be/9ytKbagNePA) | 1280 × 960 |
| CPU, RAM & input | [\[TAS\] NES Super Mario Bros. "ACE showcase" - INMU KING (CPU, RAM & Input Visualization)](https://youtu.be/Mmj5hNXTgmY) | 1280 × 800 |

Both videos show the full 19,452-frame replay included here. The lives screen lasts 141 frames (about 2.35 seconds). In the visualization, watch LATCH TOTAL climb to 2,312,259 during the ending. Both videos contain flashing images and loud audio.

## Documentation

- [Methods](METHODS.md) covers image encoding, timing and the instruments.
- [Results](RESULTS.md) distinguishes the measurements from the limitations of screenshot capture.
- [Sources and acknowledgments](SOURCES.md) identifies the music, video, game and opening TAS.

## Optional tile encoder experiments

The Python examples implement the general tile encoder and palette selector. Their synthetic tests run without a ROM, video or emulator. The repository includes the input stream. It omits the game ROM, source MV, original capture script and production pipeline. The opening FM2 alone cannot replay the recording.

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
