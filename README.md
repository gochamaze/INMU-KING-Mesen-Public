# INMU KING · Controller-driven playback in Mesen

How much video and audio can two NES controller ports carry? In this experiment, Super Mario Bros. runs in Mesen 2.1.1. After the opening game sequence, the two emulated ports carry audio samples, tile data and display controls. The player uses the game's existing graphical patterns to draw the pictures.

**The complete run has been observed in Mesen only. Physical playback remains unverified.** The [hardware notes](HARDWARE.md) describe the timing constraints, comparison points and reference hashes.

## Play in Mesen · [日本語の再生手順](#日本語の再生手順)

**Flashing images and loud audio. Lower the volume before starting.** This resets the emulated console. Save any current progress first.

1. [Download the ZIP](https://github.com/gochamaze/INMU-KING-Mesen-Public/archive/refs/heads/main.zip) and extract it. Use [Mesen 2.1.1](https://github.com/SourMesen/Mesen2/releases/tag/2.1.1) and your own Super Mario Bros. (World) NES ROM. The [reference ROM hash](HARDWARE.md#reading-round129bin) includes the header.
2. **Windows** — Copy `play.lua` and `Play-Mesen.cmd` next to your Mesen.exe. Close Mesen and drag your ROM onto `Play-Mesen.cmd`. You can also double-click it if the ROM is beside it and named `Super Mario Bros. (World).nes`.
3. **Other platforms** — From the extracted folder, run the command below with the paths to your Mesen executable and ROM. The automated test used Windows.

~~~sh
/path/to/Mesen --doNotSaveSettings --nes.allowInvalidInput=true --nes.ramPowerOnState=AllZeros --nes.randomizeCpuPpuAlignment=false --nes.randomizeMapperPowerOnState=false --nes.consoleType=Nes001 --debug.scriptWindow.scriptTimeout=10 --debug.scriptWindow.autoStartScriptOnLoad=true "/path/to/Super Mario Bros. (World).nes" "$PWD/play.lua"
~~~

The standalone [play.lua](https://raw.githubusercontent.com/gochamaze/INMU-KING-Mesen-Public/main/play.lua) embeds the controller stream. It needs no Python, source MV, external sound, file access permission or separate input file. Use the Lua script window if loading it manually, with the settings above. Mesen's movie player cannot open the raw .bin or .r08. The run starts with normal gameplay for about 67 seconds, then switches to the audiovisual sequence. The instrument panel in Round 132 was added after capture.

If the game continues normally past World 1-2, check that the script is running, verify the ROM hash and restart with the launcher. The script logs 4,809 records at frame 4,039 and 2,301,459 at frame 19,380. Stop the script before returning to normal play.

## 日本語の再生手順

**点滅と大きな音があります。音量を下げ、プレイ中のゲームを保存してから起動してください。起動時にリセットがかかります。**

1. [ZIPをダウンロード](https://github.com/gochamaze/INMU-KING-Mesen-Public/archive/refs/heads/main.zip)して展開し、[Mesen 2.1.1](https://github.com/SourMesen/Mesen2/releases/tag/2.1.1) とご自身で用意した『Super Mario Bros. (World)』のNES用ROMを使います。
2. Windowsでは Mesen.exe と同じフォルダーに `play.lua` と `Play-Mesen.cmd` をコピーします。Mesenを閉じて、ROMを `Play-Mesen.cmd` にドラッグ＆ドロップします。ほかの環境では上のコマンドのパスを変更してください。
3. 最初の約67秒は通常のマリオのプレイです。操作せずに待つと映像と音声の再生に切り替わります。内部情報の表示は動画編集で加えたものです。

元MV、Python、別の入力ファイルは不要です。手動の場合は上記の設定でROMを起動し、Luaスクリプト画面から `play.lua` を実行します。再生がずれた場合は[ROMのハッシュ](HARDWARE.md#reading-round129bin)と設定を確認し、最初から起動してください。通常プレイに戻る前にスクリプトを停止してください。

## Hardware and optional tools

[Two-port data](round129.bin) · [TAStm32 and .r08](HARDWARE.md#tastm32) · [Reader source](reader.lua.in)

To rebuild the bundled script, run `python build_replay.py` with Python 3.8+ in the extracted folder. Add `--r08` to also write a byte-identical `round129.r08`. The builder checks the stream's SHA-256 before writing. To rebuild from that copy, run `python build_replay.py round129.r08`.

実機検証用の入力ファイルは展開先で `python build_replay.py --r08` を実行すると作成できます。TAStm32の読み込み処理でデータの一致を確認しました。実機での動作は未検証です。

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
