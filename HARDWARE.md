# Hardware replay reference

**Status: Mesen playback verified. Physical replay unverified. No full replay file is available for distribution.**

Round 129 records the run in Mesen. Round 132 shows the same run with instruments added in postproduction.

## Scope

The open question is whether an original NTSC NES or Famicom with a matching Super Mario Bros. cartridge can reproduce the sequence from reset to the lives screen using controller inputs alone. Cartridge changes, direct memory writes, save states or separate audio playback would change the conditions of the experiment. The source MP4 is unnecessary for playback.

The published TAS covers only the opening. The production Lua also contains initialization and an encoded audiovisual stream. Its Mesen callbacks supply controller values in software. They do not constitute an electrical trace or a file ready for a replay device. The complete sequence cannot be reconstructed from the public FM2 or hashes alone.

## Compatibility considerations

The [opening TAS credited to ratnes](SOURCES.md#tas-inputs) ends at the World 1-2 transition. Reaching that point confirms only the opening sequence. Reset timing, poll alignment and the handling of opposing directions on both ports can affect synchronization. Later phases also depend on the replay device's input format, buffering and ability to handle multiple reads within a frame.

## Mesen reference for the production run

| Phase | Captured reference | Comparison points |
|---|---|---|
| Opening | 4,029 input polls after reset alignment. FM2 input rows 3–4,031 inclusive, counting from 1. | World 1-2 transition and consistency across runs. |
| Initialization | 641 pairs around F4030–4038. | Change in controller traffic. |
| Sustained transfer | 15,312 updates of 150 pairs each, starting around F4039. Port 1 carries DAC samples and port 2 carries picture and control bytes. | Missing or duplicated transfers, buffer underruns and any audio or video drift. |
| Ending | The apparent return to gameplay is still part of the stream. The reference recording stops at F19380. | Continuity through the fall and lives screen. |

F numbers refer to Mesen callbacks. They serve as comparison landmarks only. The payload averages about 9,015 pairs per second. This average does not specify the shortest interval between reads. A device that only changes its output once per video frame cannot reproduce this transfer.

We checked the production Lua against the separate FM2 and tape. Both matched byte for byte. Among the 4,029 selected FM2 rows, 541 on port 1 and 111 on port 2 request simultaneous left/right or up/down. These counts overlap. A device that cancels opposing directions changes the opening inputs.

### Reference identifiers

| Item | Bytes | SHA-256 |
|---|---:|---|
| Opening FM2, complete file | 93,408 | `104ce1f401a31b93a57aebd9632854d34f166c12411cc73899ffc4ec15deb17f` |
| Initialization, decoded bytes | 1,282 | `b601e215d6a7da05abc614825bbed7db68618b36a87c0efaccc686ee2dff8ade` |
| Production transfer tape | 4,593,600 | `f3868897d55bb0fa8fd0bda351cb0bb365ddb45055bde015e8beae28e4e9a09c` |
| Production Play-after.lua | 9,334,882 | `e605d8dcf074ac216c7e63781c4b222eaa6ab288b72d409ac9129b3f377f625a` |

See [Methods](METHODS.md) for the emulator measurements and [Sources](SOURCES.md) for credits and unresolved distribution questions. The replay stream contains processed footage and audio. Distribution remains pending review. The independent MV encoder produces a different sequence and is outside this test.

## Variables for comparing runs

- Scope tested (device review / opening / initialization / sustained playback / complete)
- Console model, region, cartridge revision and modifications
- Replay device, firmware, input format and connection to both ports
- Power-on or reset procedure, input alignment and timing source
- Attempts, successful attempts and last consistent checkpoint
- First divergence, observed behavior and timing uncertainty
- Controller timing measurements and uncertainty
