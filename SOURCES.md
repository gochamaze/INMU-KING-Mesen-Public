# Sources and credits

## Media

- Original song — YAJU-MC, “INMU KING” (原曲：YAJU-MC「INMU KING」)
- [Original video, revised YouTube edit](https://www.youtube.com/watch?v=RkcI7ase0H0)
- [Video materials by yjmn](https://yjmn.itch.io/inmu-king-video-materials)
- [Intro audio, Niconi Commons nc75688](https://commons.nicovideo.jp/works/nc75688)
- Game — Super Mario Bros. (1985), Nintendo
- Playback and measurement — Mesen 2.1.1 and Lua

These links identify the sources used in the experiment. The replay stream contains processed audio and visuals and the recorded opening inputs. The game ROM and source MV are omitted. No additional rights to third-party material are granted. The original creators retain their respective rights.

## TAS inputs

The [upstream FM2](https://github.com/logitsml/mario-gpt/blob/7544daae3aeae79988aa59e65440bd1b854aa2c9/movies/mario_gpt.fm2), local mario_gpt.fm2 and production smb1_ace.fm2 are identical. Git blob `137310a7893f839f391ebdabd5cc2a7a0bd3a929`. SHA-256 `104ce1f401a31b93a57aebd9632854d34f166c12411cc73899ffc4ec15deb17f`. The header reads `comment author ratnes`. Of 4,051 input rows including the initial reset, playback skips two and reads rows 3 through 4,031 inclusive. These 4,029 software input polls resulted in 4,018 controller latches in the recorded opening.

As described in the [technical notes](https://github.com/logitsml/mario-gpt/blob/7544daae3aeae79988aa59e65440bd1b854aa2c9/README.md#technical-notes-and-credits), the opening sequence builds on the work of the SMB1 ACE TAS community and [Mikola Lysenko / ratnes](https://github.com/mikolalysenko/ratnes). This project excludes the upstream language model runtime.

Special thanks to Mikola Lysenko and the SMB1 ACE and TAS communities for the discoveries that made this experiment possible.
