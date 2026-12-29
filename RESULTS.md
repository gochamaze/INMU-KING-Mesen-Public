# Extended lives screen · Mesen 2.1.1

The 19,452-frame run lasts 323.67 seconds. Compared with the [earlier edition](https://github.com/gochamaze/INMU-KING-Mesen-Public/tree/e32483d9ea03b4c33b9aa1341d00ba211432c9fe), 72 extra updates add 10,800 two-port records before the ending. The game and instrumented exports both show the lives screen for 141 frames. The instrumented ending uses Mesen logs from the extended run.

| Check | Result |
|---|---|
| Two-port records | 2,312,259 including opening and initialization |
| Transfer | 15,384 updates, 2,307,600 DAC writes checked, zero mismatches |
| F19312–19422 | 111 frames of lives display with 150 latches per frame |
| F19423–19452 | 30 frames with no additional latches |
| Independent stream replay vs instrumented capture | Nametable and OAM bytes matched at F19101–19452 inclusive |
| TAStm32 Python reader | All records rejoined byte for byte. Hardware unverified. |

SHA-256 of the 19,452 ASCII log lines (each `PPU <frame> <hex>` with one LF, decimal frames starting at 1, 2,048 nametable bytes then 256 OAM bytes in lowercase hex) is `e27ad8f2f377dc97ec7e918aa13e33fe7a3bf99ce87496fd29b85b6e14eeca82`. See [hardware notes](HARDWARE.md) for the stream and script hashes.

---

# Archived release pair · Round 129 game and Round 132 instruments

The following checks refer to the earlier 19,380-frame run. The Round 132 instrumented MP4 replaces the Round 129 instrumented export. Both use the same continuous Mesen recording.

| Round 132 check | Result |
|---|---|
| MP4 SHA-256 | `a0a9a3ff5d30d25dd9047b8cd71f6d3471cae310cb2abc68b11326ae0d0425af` |
| Frames and dimensions | 19,380 at 1280 × 800 |
| Selected nametable histogram | All 19,380 frames checked against the 960 slots |
| Decoded AAC lag | 0 samples at 11 checkpoints |
| AAC stream | Identical to Round 129 internal |
| RX, WR and MATCH indicator disagreements | 0 |
| Compressed RAM brightness threshold disagreements | 2 of 39,690,240 |
| Pre-encode comparison outside the CHR panel | Exact at F3450, F8515, F19020 and F19380 |

## Reconstruction test

On the production Windows machine, separate directories reproduced the same 4,593,600-byte transfer tape and 9,334,882-byte Lua. One used cached RGB and PCM. The other decoded the local original and revised MP4s with FFmpeg 9.1. Both used the private original tape, portrait segment, player template, FM2 and ROM. Neither test establishes independent reproduction with public files only.

- Revised tape SHA-256 `f3868897d55bb0fa8fd0bda351cb0bb365ddb45055bde015e8beae28e4e9a09c`
- Playback Lua SHA-256 `e605d8dcf074ac216c7e63781c4b222eaa6ab288b72d409ac9129b3f377f625a`

The first new standalone replay passed the memory, input and DAC checks but failed the strict PNG check. Two additional diagnostic runs compared every PNG with a previously validated local reference. Each passed the input, DAC and memory checks. The run starting with freshly decoded inputs repeated the preceding screenshot at F546. The second diagnostic run repeated it at F15416. Both failed strict image verification (19,379 of 19,380 matched in each). The frame changed between runs. These diagnostics do not establish the cause or prove what a viewer saw on a physical console. No frame correction or hash relaxation was applied.

# Archived Round 129 tests · Revised edit

The game-only and instrumented videos use one continuous Mesen 2.1.1 capture, starting at power-on and ending at the lives screen. Round 128 C supplies the picture data. Round 121 F supplies the instrumentation. This test covers local playback with external assets on one Windows machine. No independent hardware result is claimed.

## What was checked

- Compared with Round 124, 52,053 bytes changed on port 2. Port 1 was identical. The aligned emulator PCM was identical before AAC encoding.
- For each frame from 1 through 19,380, compared the screenshot with the earlier startup reference through F4038 and with the Round 128 C reference thereafter. The reference covers the intro and return frame by frame. Each of the 1,805 regular MV images before F18696 is held for eight frames. The final 16 pictures and the transition use the frame-by-frame reference.
- Reassembled the playback Lua in a separate directory with local assets. The output matched the production Lua byte for byte. The test used the same Windows profile and emulator build. The production tape is not distributed.
- Compared ordered nametable RAM and OAM snapshots (2,048 + 256 bytes per frame, excluding palette RAM), input counts and DAC writes. The instrumented run also compared the previous packet to the leading PPU writes. [Methods](METHODS.md) explains the scope of MATCH.

## Screenshot repeatability

The standalone Mesen test runner produced different PNG hashes on some runs even when nametable RAM, OAM, controller totals and DAC values agreed. In one recorded run the screenshot repeated the previous image at F8280, F14824, F17544 and F18894. The mechanism behind this variability remains unresolved. The first run retained only an aggregate digest, so its exact differences are unknown.

Keep the PNG check strict. If it fails after the memory and audio checks pass, report a screenshot mismatch. Save the ordered VID rows and locate the differing frames before drawing conclusions about playback. Do not substitute a new hash solely to pass the test. The reference below is the full sequence independently checked against the earlier images.

The continuous capture and one isolated replay matched each other across all 19,380 PNGs. The earlier image comparison found zero differing frames. Two later standalone tests passed the memory and DAC checks but failed the PNG check. Standalone screenshot repeatability remains an open issue.

## Production results

| Measurement | Result |
|---|---:|
| Initialization pairs | 641 |
| Transfer pairs | 2,296,800 |
| DAC value mismatches | 0 |
| Leading PPU sequences matched | 15,312 / 15,312 |
| Frames changed from Round 124 | 13,968 (first F4136, last F18927) |
| Duration per MP4 | 322.469 s |
| Game / instrumented size | 1280 × 960 / 1280 × 800 |
| AAC offset against aligned source PCM | 0 samples at 7 / 11 checkpoints respectively |
| RX, WR and MATCH indicator disagreements | 0 |
| RAM brightness threshold disagreements | 2 / 39,690,240 cell observations |

RAM disagreements refer to classifying newly changed cells by luminance after H.264 compression. They do not indicate a difference in emulator RAM. The screen area of both exports was checked at 64 × 48 in grayscale on every frame. Median frame mean absolute error was 1.67 on a 0–255 scale, with a peak of 6.05 at F4244. The panels use different scaling. Audio checks cover encoding alignment at sampled times.

## SHA-256

| Item | Digest |
|---|---|
| Nametable RAM and OAM sequence | `59fc1f87ae119f2eadef40aa3842556903cf4f52329aa816ae96a4b82393dc3d` |
| PNG sequence | `7e1d5a2f8fbc107ab77c073365aa08ee1ef1d62ff004a0781df6ba1d80bc11e1` |
| Game MP4 | `18fc359e3f492360f61eac63536aeefbbbdab945cc060fd45c20ca4ef4bd1457` |
| Instrumented MP4 | `d92253f108ee43712bcfd1eb1441abc88896800246697b6fa4e7ecab8846d54b` |
