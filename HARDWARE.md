# Hardware replay reference

**Status: Mesen playback verified. Physical replay unverified.**

[Download INMU-KING-Lives.r08](https://raw.githubusercontent.com/gochamaze/INMU-KING-Mesen-Public/main/INMU-KING-Lives.r08) or use the identical `round129.bin` in this revision. The [earlier edition](https://github.com/gochamaze/INMU-KING-Mesen-Public/tree/e32483d9ea03b4c33b9aa1341d00ba211432c9fe) has a shorter ending. Check the hash before comparing runs.

Start playback immediately after reset. Trimming the input stream to match a video excerpt will break synchronization. The lives screen spans frames 19,312 through 19,452. The console reads the last input at frame 19,422.

## Scope

The open question is whether an original NTSC NES or Famicom with a matching Super Mario Bros. cartridge can reproduce the sequence from reset to the lives screen using controller inputs alone. Cartridge changes, direct memory writes, save states or separate audio playback would change the conditions of the experiment. The source MP4 is unnecessary for playback.

## Reading round129.bin

[round129.bin](round129.bin) contains the full logical input sequence. It is a headerless binary file of 4,624,518 bytes (2,312,259 records). SHA-256 `23123d0a38daac41d6c88e832f4e73561966ff415d1d770de707b1e6f27b5d9d`. It contains no timestamps, reset commands or padding. A device-specific adapter is required.

| Phase | First byte (zero-based) | Records |
|---|---:|---:|
| Opening | 0 | 4,018 |
| Initialization | 8,036 | 641 |
| Audiovisual transfer | 9,318 | 2,307,600 |

1. Arm both ports at reset. Start at record zero on the first falling edge of the controller latch after reset. The reference used Mesen 2.1.1, NES-001, NTSC, zeroed RAM, fixed CPU/PPU alignment and mapper power state, and allowed opposing directions. The game image including its header had SHA-256 `0b3d9e1f01ed1668205bab34d6c82b0e281456e137352e4f36a9b2cfa3b66dea`.
2. Each 1-to-0 transition of bit 0 written to $4016 loads one record for both ports. Record i has port 1 at byte 2i and port 2 at byte 2i+1. Advance once per latch, including across phase boundaries. Never advance on a video frame boundary alone.
3. Return bit 7 first through bit 0 last on each port's own successive reads ($4016 and $4017). In button terms this is A, B, Select, Start, Up, Down, Left, Right. A one is pressed at the CPU-visible data bit. Preserve simultaneous opposites. Each port shifts independently. The verification reader shifted in zeros. Electrical polarity and clock timing depend on the adapter.
4. Stop consuming records at EOF. Do not loop. The production reader would supply 0x40, 0x00 on further latches. The last record is consumed at F19422. Let the console continue for another 30 frames through F19452.

The opening was captured from actual emulated reads. 4,029 software polls yielded 4,018 latches. Concatenating one record per FM2 row would shift the rest of the run. The remaining two sections preserve the production bytes unchanged.

### Verification of the exported file

A second Mesen run supplied only the flat stream through controller read callbacks after reset. It consumed 4,809 records by the end of F4039 and 2,312,259 by F19422, with the count unchanged at F19452. All 2,307,600 compared DAC writes matched. The [verification log](RESULTS.md) covers all 19,452 frames. Nametable and sprite memory matched the instrumented run over the last 352 frames. This checks the logical stream. The timing margins, reset behavior and electrical interface of a physical device remain untested.

## TAStm32

Use the included `INMU-KING-Lives.r08` directly. The [upstream r08 reader](https://github.com/Ownasaurus/TAStm32/blob/master/python/r08.py) with players [1, 5] returned 2,312,259 two-byte records that rejoined byte for byte. These numbers identify the first data lane of each port.

This test covers file parsing only. USB delivery, firmware behavior, short latch intervals and physical synchronization remain unverified. For emulator playback use [the Mesen instructions](README.md).

## Compatibility considerations

The upstream [opening TAS credited to ratnes](SOURCES.md#tas-inputs) ends at the World 1-2 transition. Reaching that point confirms only the opening sequence. Reset timing, poll alignment and the handling of opposing directions on both ports can affect synchronization. Later phases also depend on the replay device's input format, buffering and ability to handle multiple reads within a frame.

## Mesen reference for the production run

| Phase | Captured reference | Comparison points |
|---|---|---|
| Opening | 4,029 input polls after reset alignment. FM2 input rows 3–4,031 inclusive, counting from 1. | World 1-2 transition and consistency across runs. |
| Initialization | 641 pairs around F4030–4038. | Change in controller traffic. |
| Sustained transfer | 15,384 updates of 150 pairs each, starting around F4039. Port 1 carries DAC samples and port 2 carries picture and control bytes. | Missing or duplicated transfers, buffer underruns and any audio or video drift. |
| Ending | The apparent return to gameplay is still part of the stream. The lives screen spans F19312–19452 inclusive. The first 111 frames still consume input and the last 30 do not. | Continuity through the fall and lives screen. |

F numbers refer to Mesen callbacks. They serve as comparison landmarks only. The payload averages about 9,015 pairs per second. This average does not specify the shortest interval between reads. A device that only changes its output once per video frame cannot reproduce this transfer.

The opening is unchanged from the earlier verified run. Among the 4,029 selected FM2 rows, 541 on port 1 and 111 on port 2 request simultaneous left/right or up/down. These counts overlap. A device that cancels opposing directions changes the opening inputs.

### Reference identifiers

| Item | Bytes | SHA-256 |
|---|---:|---|
| Opening FM2, complete file | 93,408 | `104ce1f401a31b93a57aebd9632854d34f166c12411cc73899ffc4ec15deb17f` |
| Initialization, decoded bytes | 1,282 | `b601e215d6a7da05abc614825bbed7db68618b36a87c0efaccc686ee2dff8ade` |
| Production transfer tape | 4,615,200 | `f2820eb200e04a0b046e16c907d8a1d750390ec50905702a9b1ee33bc7e3513b` |
| Bundled play.lua | 9,259,830 | `89f77e83122a6df0e12c523f1e1303819e966381633d9801d7ff66767a497a03` |

See [Methods](METHODS.md) for the emulator measurements and [Sources](SOURCES.md) for credits. The independent MV encoder produces a different sequence and is outside this test.

## Variables for comparing runs

- Scope tested (device review / opening / initialization / sustained playback / complete)
- Console model, region, cartridge revision and modifications
- Replay device, firmware, input format and connection to both ports
- Power-on or reset procedure, input alignment and timing source
- Attempts, successful attempts and last consistent checkpoint
- First divergence, observed behavior and timing uncertainty
- Controller timing measurements and uncertainty
