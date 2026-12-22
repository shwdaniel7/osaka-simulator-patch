<div align="center">

<img src="assets/banner.svg" alt="Ayumu Kasuga's Mail-Order Life: English and modern PC patch" width="100%">

**English** • [Português](README.pt-BR.md)

[Today's offers](#todays-offers) • [How to order](#how-to-order) • [Manual](#the-manual-she-wont-read) • [Returns](#returns) • [Fine print](#the-fine-print) • [Staff](#staff)

</div>

Osaka loves TV shopping. She buys things and never reads the instructions.

In *Osaka Simulator*, a 2003 desktop game, you look after her room and decide what she buys. This patch translates it into English or Brazilian Portuguese and fixes it for modern PCs, where her hair sometimes went missing.

<div align="center">
<img src="assets/tv-ad.png" alt="Osaka sitting in her room while the TV advertises an Iron-Rich Frying Pan for ¥2,200" width="80%">
</div>

<img src="assets/divider.svg" alt="" width="100%">

## Today's offers

| Product | Price |
|:--|--:|
| **Hair That Stays On**<br>Body parts no longer turn invisible or bright blue | ~~¥9,800~~ ¥0 |
| **Monitor-Sized Fullscreen**<br>Runs at your screen's own resolution, where the original stopped at 1280x1024 | ~~¥45,000~~ ¥0 |
| **4:3 Big Window**<br>1280x960, was 1280x1024 | ~~¥3,400~~ ¥0 |
| **95 Products You Can Read**<br>From the Kotatsu to the Jintan-Powered Teleporter | ~~¥198,500~~ ¥0 |
| **Window That Stays on the Screen**<br>The big one used to open with a piece hanging off the edge | ~~¥2,300~~ ¥0 |
| **Menus You Can Read Too**<br>Also the splash screen, TV caption, ending title and error messages | ~~¥5,300~~ ¥0 |
| **Português do Brasil**<br>The whole translation again, for Brazil. The patch asks which one you want | ~~¥7,000~~ ¥0 |

Voices and songs are still in Japanese. The jokes behind the products are explained in the [product notes](NOTES.md).

<div align="center">
<img src="assets/settings.png" alt="The settings menu in English" width="60%">
</div>

## How to order

The game is not in the box. You need your own copy of the last release, the one marked "final". The [Osaka Simulator fan site](https://osakasimulator.pages.dev/) has more about it.

1. Download `OsakaPatch.exe` from the [latest release](../../releases/latest).
2. Put it in the game folder, next to `tsu_han.exe`.
3. Close the game, double-click `OsakaPatch.exe` and pick a language. Run it again whenever you want to switch.
4. Open `tsu_han.exe`.

The patch doesn't touch your save or your settings.

## The manual she won't read

Leave the game running. Now and then an ad plays on the TV. Click it to buy the product before Chiyo's dad runs out of patience. Osaka will use it when she feels like it, and probably not the way it was meant to be used.

| Do this | To |
|:--|:--|
| Drag the middle of the window | Look around |
| Drag the top edge | Move the window |
| Mouse wheel | Zoom |
| Shift + left click | Keep zooming |
| Right click | Open the settings |

In the settings, *Bubble / Rect / Full* is the shape of the window. *Hirahira* means "flutter", and turning it off keeps some of the clothes in the closet.

## Returns

The patch keeps your original files in `original_jp`, inside the game folder. To put them back, open a terminal in the game folder and run:

```powershell
.\OsakaPatch.exe --restore
```

## The fine print

- Tested on Windows 10 with an AMD card, at 1920x1080 and 100% scaling. Other scaling settings are untested.
- I checked all 95 product names as images, but have only seen four of them on the TV in the game. I found no trace of 16 of them in the game's code, so those may never be on sale.
- Three prices are wrong in the Japanese original, and I left them alone. The Lovely Pillow is advertised at ¥4,200 and costs ¥4,800, the Hard Hat is advertised at ¥3,500 and costs ¥350, and "It's a Hat, na no da" is advertised at ¥5,280 and costs nothing.
- Your antivirus may complain about `OsakaPatch.exe` or the patched `tsu_han.exe`. The first is a Python script packed into a program, the second is a modified program. You can also run the script yourself, as explained below.
- To check your download, run `Get-FileHash OsakaPatch.exe` in PowerShell. It should match the SHA-256 next to the file on the [release page](../../releases/latest).
- If your version of the game is different, the patch stops before changing anything.
- [OsakaSimulatorRecomp](https://github.com/carvalho-xx/OsakaSimulatorRecomp), a separate port for Linux and Windows, expects the original game files. Give it an unpatched copy.

If something looks wrong, open an issue.

<details>
<summary>For people who do read instructions</summary>

<br>

`osaka.py` reads the game's `.bin` files. Each one is a bunch of files stuck together and XORed with a 4-byte key, with the index inside `tsu_han.exe`.

`patch.py` redraws the images with the fonts on your PC, repacks the files and patches the program. It checks the result before saving.

The missing hair came down to one wrong byte. The game copied materials without setting their transparency, so they got whatever was in memory.

To run the script without `OsakaPatch.exe`, install [Python](https://www.python.org/downloads/) 3.10 or newer, download this repository and open a terminal in it:

```powershell
python -m pip install pillow
python patch.py "C:\path\to\Osaka Simulator"
```

Add `--pt` for Portuguese. To change a translation, edit `texts.py` and run it again. It always starts from the originals.

GitHub Actions builds `OsakaPatch.exe` from this code and publishes a new release whenever the patcher changes on `main`.

SHA-256 of the supported `tsu_han.exe`:

```
2bdf5be89f1ce01fbf9b5dc034e3ab4ee9c3960f2f508cc968a1a657c1f304d0
```

</details>

<img src="assets/divider.svg" alt="" width="100%">

## Staff

春日歩の通販生活 (*Ayumu Kasuga's Mail-Order Life*) was made by [hirahira.net](http://www.hirahira.net/).

| Job | Who |
|:--|:--|
| Application programmer | GG |
| System programmer | Dide |
| Lead designer | yst |
| Sound design | zakky, PE-JUN |
| Vocals and lyrics | yuko |
| Kansai dialect | K-mi |
| Special thanks | Oyadi |

Kiyohiko Azuma created *Azumanga Daioh* and Osaka.

The controls and the look of this page come from the [fan site](https://osakasimulator.pages.dev/) by kemunian.

Patch and translation by [shwdaniel7](https://github.com/shwdaniel7), with help from Claude.

This is an unofficial fan project, not affiliated with hirahira.net or Kiyohiko Azuma. The game and its characters belong to their owners. The [MIT license](LICENSE) covers only the code of this patch. Please don't upload game files or patched executables here, including in issues.
