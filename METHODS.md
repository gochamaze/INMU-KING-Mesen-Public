# Video and audio over controller inputs

## What the recording shows

Mesen recorded 19,452 NTSC frames from startup to the lives screen (about 323.67 seconds). The game-only video shows the emulator output. The instrumented version adds meters drawn offline from controller, CPU, memory and audio logs. Those meters are outside the console display.

## Encoding the release candidates

1. Downsample the 1920 × 1080, 24 fps source to 320 × 180 RGB. Map it to 256 × 240 pixels and present the output at 4:3.
2. Divide the screen into 32 × 30 cells of 8 × 8 pixels. Use the 256 patterns from the sprite CHR bank as background tiles. The 960 cells do not consume 960 hardware sprites.
3. Enhance local contrast and match the mean brightness, shading and fine detail of each cell. A small preference for the previous tile reduces flicker. Fragments of the game graphics define contours and clothing folds.
4. Choose a warm, blue, pale or teal palette per 16 × 16 region with support from adjacent frames. The full scene receives color, with extra emphasis on blue clothing. The title uses dedicated treatment to preserve strokes and letter spacing.
5. Each picture contains 960 tile IDs and 64 attribute bytes. Eight updates of 128 bytes fill the hidden nametable before display switches. The picture rate is about 60.099 / 8 = 7.512 fps. The recording runs at the emulator frame rate.

## When the input changes

| Frame | Observation |
|---|---|
| Start through World 1-2 | Lua supplies both ports from the [external TAS movie](SOURCES.md). |
| Around F3532 | The CPU trace shows code executing in RAM. |
| F4030–4038 | Controller reads receive 641 initialization pairs. The player checks 752 bytes of program data in RAM. |
| F4039 | High-speed transfer begins at 150 bytes per port per update. |
| F4040 | First match between preceding input and the leading write sequence. |
| Around F4256 | The MV follows the color bars, portrait and static. |
| F19020 | Reception and writes continue as the underground scene returns. |
| F19312–19452 | Lives screen, 141 frames including 72 extra updates in the input stream. |
| F19422 | Last input record. The console runs 30 more frames. |

Arbitrary code execution (ACE) lets the CPU leave the game's normal control flow and execute a program in RAM. After the external input sequence, Lua returns serial values for both controllers and checks the loaded program in RAM. The emulator receives no MP4.

## Bandwidth and audio

| Quantity | Value |
|---|---|
| Port 1 | Primarily seven-bit DAC samples stored in bytes |
| Port 2 | Eight-bit video, palette, sprite and control data |
| Transfer | 150 pairs × 15,384 updates = 2,307,600 pairs |
| Tape | 4,615,200 bytes excluding normal input and initialization |
| Nominal sample rate | About 9,015 samples/s with some interval variation |

The source is converted to mono and scaled to the DAC range. Static also uses the internal noise channel. The ending simulates a return to gameplay while playback continues. The final mix comes from Mesen. Matching DAC values alone cannot establish identical mixed audio.

## Instruments

- CPU divides elapsed cycles by execution address. Transfer counts alone cannot establish spare capacity.
- XY plots simultaneous port 2 values horizontally and port 1 vertically. Seven-bit audio narrows the vertical range. Check axis magnification after zooming.
- CHR tracks pattern use. OAM contains sprite positions and attributes. RAM Δ counts bytes whose values changed since the preceding frame. Repeated writes of the same value do not count.
- MATCH compares the expected leading transfer with recorded register writes after execution. It checks addresses, order, data and requested extra sprite transfers. Later address sequences, final pixels and audio are outside its scope.

## Source edits

The original has 5,813 source frames and the revision has 5,823. Each uses its own audio. Round 129 applies to the revision only. The portrait and return also differ from the earlier edit. Verifying playback of an encoded input stream leaves raw-media encoding, physical input timing and console playback unverified.

## Round 129 finishing passes (original edition)

The frame numbers below count Mesen frames starting at one. MV timestamps are relative to F4256. Each of the 1,821 MV pictures occupies eight display frames.

- **Portrait.** The Round 126 F treatment places sprite details over repeated forehead patterns while retaining the suit shading and lettering.
- **Color.** Cool midtones separate the shirt and warm skin from the surroundings. The selector checks for saturated blue pixels before softening blue on glass and sky. A three-picture check suppresses isolated neutral-to-teal reversals.
- **Dance.** From MV picture 944 through 981 inclusive (zero-based), one palette normally used for teal carries red clothing. The warm skin palette remains available. The next shot restores teal.
- **White detail.** Round 128 C protects low-saturation bright regions and neighboring edge cells on the two shirts and in the smoke. Only palette selectors change in those regions. The underlying tile IDs remain intact. The shot windows and spatial bounds are specific to this edit.
- **Return.** The police-car highlights stay pale blue until vertical scrolling begins at F18888. Some highlights change then, and the next palette step follows at F18896. At F18928 the image is black. The scroll simulates sync loss within normal emulator timing. The underground sequence continues to receive playback data through the fall. The original game logic does not resume.

## Round 123 experiment

[adaptive_color.py](adaptive_color.py) requires NumPy and Pillow. Pass one RGB uint8 array per frame, in order. Create one selector per clip.

~~~python
from adaptive_color import PaletteSelector

selector = PaletteSelector(grid=(16, 15))
for rgb in frames:
    indices = selector(rgb)  # shape (15, 16)
~~~

**Reusable logic.** Measure pixel support for warm, blue and teal before averaging votes. Weak support favors neutral. Reduce dark noise and raise the blue threshold on bright surfaces. Retain a small preference for the previous choice only where RGB remains similar. A large global change disables that preference. The default palette roles fit this four-palette layout. Replace evidence scoring for other hues. The selector alone cannot encode tiles, audio or controller data.

**Production choices.** The local adapter multiplies blue support by 1.24 across the image. It uses no person detector. Revisit pictures within four samples of an RGB mean absolute difference of at least 1.25 between the edits. Preserve zero-based title indices 77–93 and ending indices 1807–1820. Keep all existing tile IDs, sound and control bytes. The prior tile choices still reflect the artwork and contrast settings of this project.

**Checks.** Attribute bytes changed in 1,259 pictures. At 928 sampled pictures with a mean absolute difference of at least 25 on the 0–255 scale, the share of cells receiving a non-neutral palette fell from 85.21% to 2.23% among cells whose mean RGB range was below 20. For strong blue cells (B−R > 45 and B−G > 25), blue assignment fell from 100% to 92.91%. These are palette statistics, not semantic accuracy. Brief A–B–A reversals fell from 152 to 32 for cells with mean absolute channel changes below 8 on each side. Neutral still includes a pale blue highlight.

The original Mesen run reached F19380 with zero DAC mismatches. One capture per picture matched the tile renderer for 1,790 regular pictures and the previous capture for the 31 protected pictures. These figures describe the intermediate Round 123 run. See [release tests](RESULTS.md) for the final recording.
