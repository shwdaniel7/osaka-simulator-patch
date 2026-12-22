"""English + modern PC patch for Osaka Simulator. Usage: python patch.py [game folder] [--restore]
Originals are kept in <game>/original_jp and are always the input, so it can be re-run. Needs Pillow and Windows fonts."""
import hashlib, io, shutil, struct, sys, traceback
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from osaka import BASE, TEX, entries, xor

FILES = {  # SHA-256 of the original files that get changed
    "tsu_han.exe": "2bdf5be89f1ce01fbf9b5dc034e3ab4ee9c3960f2f508cc968a1a657c1f304d0",
    "model/texture01.bin": "54eac6ebec06cfafdae8993d99cb78b3c4820958808eb1fe5c622537ddcfe02b",
    "model/texture02.bin": "9314f5f4ea5544ba4915283c1e6653f392d79a9de3f720352fe18a1eb82f61e4",
    "model/texture03.bin": "fda3a6993ad8f8b5dde5e8a71fe9b29c6d9729335147f893278ee8327b8bd9b7"}
MANIFEST = "tsu_han.exe.manifest"
TITLE = "Ayumu Kasuga's Mail-Order Life"
RED, WHITE = (128, 0, 0), (255, 255, 255)

ITEMS = """Kotatsu|15,800;Body Blade|9,800;Domohorn Twinkle|1,980;Punching Bag|19,800;Bust Enhancer|9,800;Lovely Pillow|4,200
Sword of Light|7,800;Ginger|45,000;Super Long-Reach Pruner|5,980;Straw Hat|3,200;Nurse Cap|4,900;Feel Like a Maid|5,800
Black-Rimmed Glasses|2,400;Cat Ears|3,500;Bear Ears|3,500;Bunny Ears|3,500;Asuka Ears|7,000;Kitty Tail|5,000
Vibration Machine|26,000;High-Sensitivity! Yokai Antenna|4,500;Eyeball Dad|5,300;Magical! Shampoo Hat|1,980;Star★Glasses|2,350
Android Sensor|29,800;Angel's Cast Halo|14,000;Gray Wings|13,500;Jintan-Powered Teleporter|12,500;Deluxe Kitchen Knife|2,850
Iron-Rich Frying Pan|2,200;Deep Pot|3,200;Chiyo Pigtails|2,500;Detachable-Handle Pan|3,800;Conga|26,000;Mandarin Orange|350
La-d-le|1,980;Teacup|2,300;Dad Hat|3,400;Monkey Ears|3,500;Monkey Tail|5,200;It's a Hat, na no da|5,280;Anti-Alien Hat|6,200
Summer Hat|1,670;Spiral Pigtails|2,450;Hard Hat|3,500;Cool Wind Chime|1,200;Mini Fridge|25,000;Ion Fan|9,800;Manga|580
Vinyl Pool|3,400;Shaved Ice Maker|15,800;Special Ice Cream|300;Ice Pop|150;Extra-Rich Milk|450;Primeval Meat|2,800
Melo~n Bread|250;Chunky Anpan|300;Summer Dress|12,800;Teal Hat|4,300;Orange Dress|12,800;Manga Artist's Hat|5,600
Two-Piece Swimsuit|24,000;Rangefinder Camera|198,500;Sleepy Pajamas|3,200;Red Tracksuit|4,500;Kung Fu Tracksuit|5,600
Feel Like a Cheerleader|8,500;Yamayuri Uniform|75,000;Magic Academy Uniform|45,300;Easygoing High Uniform|35,000
Momo Outfit|67,000;Little Devil Outfit|98,500;Tutu|9,800;Leotard|7,500;Pink One-Piece Swimsuit|5,600;Green Bikini|6,500
Gym Wear: Bloomers|3,780;Gym Wear: Spats|3,500;Brown Bikini|7,500;School Swimsuit|5,600;Exercise Wear|6,980
Wind-Power Henshin Belt DX|32,000;Little Devil Bat Wings|3,200;Little Devil Bracelet (R)|2,300;Little Devil Choker|4,500
Red Hood|1,800;Poor Man's Antenna|150;Witch Hat|8,300;Ayanami Ears|7,000;Momo Radar|7,800;Kosmos Headgear|12,500
Little Devil Pigtails w/ Skulls!|3,000;Ribbon Straight from Heaven|1,600;Actually Amazing Diabolo|5,300
Moisturizing Ion Dryer|7,500;Little Devil Bracelet (L)|2,300""".replace("\n", ";").split(";")

def text(im, xy, s, size, fill, anchor="mm", width=None, face="trebucbd"):
    """Draw s at xy, shrinking until it fits width."""
    d = ImageDraw.Draw(im)
    font = ImageFont.truetype(face + ".ttf", size)
    while width and d.textlength(s, font) > width:
        size -= 1
        font = ImageFont.truetype(face + ".ttf", size)
    d.text(xy, s, fill, font, anchor)

def tv_item(im, item):
    name, price = item.split("|")
    a = Image.new("L", im.size)
    text(a, (9, 17), name.replace("★", "*"), 25, 255, "lm", 238, "comicbd")
    text(a, (248, 46), "¥" + price, 28, 255, "rm", None, "ariblk")
    out = Image.new("RGBA", im.size, WHITE + (0,))
    out.putalpha(a)
    return out

def config(im):
    d = ImageDraw.Draw(im)
    cream, red, grey = (255, 245, 217, 255), (207, 103, 110, 255), (150, 142, 145, 255)
    blue, dark = (126, 159, 214, 255), (75, 69, 87, 255)
    d.rectangle((22, 29, 56, 63), blue)
    star = Image.new("RGBA", (60, 60), blue[:3] + (0,))
    text(star, (30, 30), "Settings", 11, cream, width=43)
    star = star.rotate(8, Image.Resampling.BICUBIC)
    im.alpha_composite(star, (7, 16))
    for x0, y0, y1, y, right, s, w in ((121, 43, 67, 52, 170, "Resolution", 49), (121, 83, 107, 92, 170, "Shape", 49),
            (258, 43, 67, 52, 318, "Lock position", 74), (258, 83, 107, 92, 318, "Always on top", 74), (258, 131, 154, 138, 318, "Auto camera", 74),
            (258, 164, 187, 170, 318, "Hirahira", 74), (258, 193, 215, 199, 318, "Sound", 74)):
        d.rectangle((x0, y0, 319 if right == 318 else 170, y1), cream)
        text(im, (right, y), s, 12, red, "rm", w)
    for y, labels in ((35, ((187, "L"), (210, "M"), (232, "S"), (332, "Off"), (353, "On"))), (75, ((187, "Bubble"), (210, "Rect"), (232, "Full")))):
        for x, s in labels:
            d.rectangle((x - 7, y - 6, x + 7, y + 6), cream)
        for x, s in labels:
            text(im, (x - 7 if s == "Bubble" else x, y), s, 10, grey)  # too wide to be centred on its button
    for y0, s in ((229, "Money"), (250, "Completion")):
        d.rectangle((113, y0, 153, y0 + 13), cream)
        text(im, (114, y0 + 7), s, 13, red, "lm")
    for box, bg, s, fg in (((428, 13, 474, 27), (255, 183, 99, 255), "initialize", (139, 20, 25, 255)),
            ((434, 98, 461, 111), (61, 52, 79, 255), "quit", cream), ((440, 180, 464, 193), (207, 83, 98, 255), "ok", cream)):
        d.rectangle(box, bg)
        text(im, ((box[0] + box[2]) // 2, (box[1] + box[3]) // 2), s, 11, fg)
    d.rectangle((333, 362, 423, 379), (143, 181, 172, 255))
    text(im, (334, 370), "Quit game?", 17, dark, "lm", 96)  # the game draws ok/cancel right of x=433
    d.rectangle((328, 435, 433, 484), (202, 215, 174, 255))
    text(im, (330, 443), "Reset settings", 14, dark, "lm", 102)
    text(im, (330, 458), "and purchases?", 14, dark, "lm", 102)
    text(im, (330, 475), "(from next launch)", 11, (115, 116, 113, 255), "lm", 102)
    d.rectangle((207, 491, 226, 511), red[:3] + (0,))  # yen sign that follows the amount
    yen = Image.new("L", im.size)
    text(yen, (216, 503), "¥", 17, 255, "mm", None, "ariblk")
    im.paste(red, mask=yen)
    return im

def telop(im):
    ImageDraw.Draw(im).rectangle((20, 136, 250, 168), RED)
    text(im, (133, 142), "Ayumu Kasuga's", 25, WHITE)
    text(im, (133, 168), "Mail-Order Life", 25, WHITE)
    return im

def dial(im):
    ImageDraw.Draw(im).rectangle((0, 194, 255, 255), RED)
    text(im, (96, 224), "Money", 60, WHITE, "mm", 176)
    return im

def congratulations(im):
    line = Image.new("RGB", (512, 36))
    text(line, (256, 18), TITLE, 22, WHITE, face="trebuc")
    # fake the original horizontal motion blur: average of shifted copies
    blur = line.resize((24, 36), Image.Resampling.BOX).resize((512, 36), Image.Resampling.BICUBIC)
    glow = Image.merge("RGB", [c.point(lambda v, k=k: int(v * k)) for c, k in zip(blur.split(), (.25, .45, .55))])
    im.paste(Image.composite(line, glow, line.convert("L")), (0, 64))
    im.paste(line.filter(ImageFilter.BoxBlur((5, 1))).point(lambda v: v // 2 + v // 4), (0, 257))
    return im

IMAGES = {"CONFIG": config, "SC_MOZI": telop, "DIALNUMBERS": dial, "END_CONGRATULATIONS": congratulations}

def put(exe, off, old, new, slot):
    """Replace bytes after checking what is there; new is NUL padded to slot."""
    assert exe[off:off + len(old)] == old, hex(off)
    assert len(new) <= slot, (new, slot)
    exe[off:off + slot] = new.ljust(slot, b"\0")

def patch_exe(exe):
    # Material copy constructor forgot the transparency field [+0x40] (heap garbage -> invisible body parts)
    put(exe, 0x698B3, b"\x89\x5e\x58", b"\x89\x5e\x40", 3)
    # getWidth/getHeight: fullscreen = GetSystemMetrics (native), large window 1280x960 (4:3) instead of 1280x1024
    put(exe, 0x5A430, bytes.fromhex("568bf18b06ff5040"), bytes.fromhex(
        "8b41188b500c83fa0274238b4808b88002000085c97416b82003000049740eb80005000085d27505b8b0040000c36a00ff1530354e00c3"), 0x50)
    put(exe, 0x5A480, bytes.fromhex("568bf18b06ff5040"), bytes.fromhex(
        "8b41188b500c83fa0274358b480885d27417b8e001000085c97424b85802000049741cb8c0030000c3b88002000085c9740db820030000497405b8b0040000c36a01ff1530354e00c3"), 0x62)
    # Window position: the game only fixed it when almost all of the window was off screen. Keep all of it inside,
    # or at least its top left corner when it is bigger than the screen
    put(exe, 0x27469, bytes.fromhex("84c075208b138b0f"), bytes.fromhex(
        "84c075156a00ff1530354e002b033b077d028907833f007d06c70700000000").ljust(42, b"\x90"), 42)
    put(exe, 0x274A9, bytes.fromhex("84c075218b55008b07"), bytes.fromhex(
        "84c075166a01ff1530354e002b45003b077d028907833f007d06c70700000000").ljust(43, b"\x90"), 43)
    # Going from Bubble straight to Full skipped the code that removes the bubble shape from the window
    put(exe, 0x2788D, bytes.fromhex("0f8580000000"), b"\x90" * 6, 6)
    for off, old, new, slot in (  # slot = room up to the next string, NUL included
            (0x106EFC, "// ShaderMode(0:ハードウェア", "// ShaderMode(0:Hardware if available 1:Always software)\n", 80),
            (0x108790, "春日歩の通販生活", "Ayumu's Mail Order", 20),
            (0x1087B4, "起動に失敗", "Failed to start.\n\nThe settings file will be reset.", 57),
            (0x1087F0, "起動失敗", "Start error", 12),
            (0x1087FC, "", "Files needed to start could not be loaded.\n\nIf you only have the update patch,\nyou also need the main program.\n\nSee http://www.hirahira.net/", 176)):
        put(exe, off, old.encode("cp932"), new.encode("ascii") + b"\0", slot)
    put(exe, 0x120990 + exe[0x120990:0x1209B4].index("終了".encode("utf-16le")), "終了(&X)".encode("utf-16le"), "E&xit".encode("utf-16le"), 12)
    # Splash bitmap: 24bpp bottom-up DIB, stride needs no padding (452 * 3)
    o, n = 0x120EF8 + 40, 452
    im = Image.frombytes("RGB", (n, n), bytes(exe[o:o + n * n * 3]), "raw", "BGR", 0, -1)
    bg = im.getpixel((95, 50))
    ImageDraw.Draw(im).rectangle((23, 84, 167, 104), bg)
    text(im, (95, 94), "Ayumu's Mail-Order Life", 14, WHITE, width=144)
    exe[o:o + n * n * 3] = im.tobytes("raw", "BGR", 0, -1)

def find_game(args):
    places = [Path(a) for a in args] or [Path(sys.argv[0]).resolve().parent, Path.cwd()]
    for p in places:
        if (p / "tsu_han.exe").is_file():
            return p
    sys.exit("tsu_han.exe not found. Put this program in the game folder, or pass the folder: \"C:\\path\\to\\Osaka Simulator\"")

def original(path, sha):
    return path.is_file() and hashlib.sha256(path.read_bytes()).hexdigest() == sha

def backup(game, src):
    for name, sha in FILES.items():
        if not original(game / name, sha) and not original(src / name, sha):
            sys.exit(f"{name} is missing or does not match the supported version (the last release, 'final'). Nothing was changed.")
    for name, sha in FILES.items():
        if not original(src / name, sha):
            (src / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(game / name, src / name)

def restore(game, src):
    for name, sha in FILES.items():
        if not original(src / name, sha):
            sys.exit(f"No valid backup of {name} in {src}. Nothing was changed.")
    for name in FILES:  # the exe comes first: if the game is running this fails before touching the rest
        shutil.copy2(src / name, game / name)
    (game / MANIFEST).unlink(missing_ok=True)
    print("OK: original Japanese version restored")

def patch(game, src):
    backup(game, src)
    exe = bytearray((src / "tsu_han.exe").read_bytes())
    orig, bins, done = bytes(exe), {}, []
    items = iter(ITEMS)
    for tex in ("texture01", "texture02", "texture03"):
        data, out = xor((src / f"model/{tex}.bin").read_bytes(), TEX[tex][1]), b""
        for t, off, size, name in entries(orig, tex):
            raw = data[off:off + size]
            edit = (lambda im: tv_item(im, next(items))) if name.startswith("TV_ITEM") else IMAGES.get(name)
            if edit:
                im = Image.open(io.BytesIO(raw))
                orientation = im.info["orientation"]
                new = edit(im.copy())
                assert (new.size, new.mode) == (im.size, im.mode), name
                f = io.BytesIO()
                new.save(f, "TGA", compression="tga_rle", orientation=orientation)
                raw = f.getvalue()
                done.append((tex, name, new))
            struct.pack_into("<II", exe, t, len(out), len(raw))
            out += raw
        bins[tex] = xor(out, TEX[tex][1])
    assert next(items, None) is None and len(done) == 99, len(done)
    patch_exe(exe)
    # Self-check: re-read the result through the patched tables; untouched entries identical, edited ones decode to what was drawn
    edited = {(t, n): im for t, n, im in done}
    for tex, blob in bins.items():
        new, old = xor(blob, TEX[tex][1]), xor((src / f"model/{tex}.bin").read_bytes(), TEX[tex][1])
        for (_, o1, s1, n), (_, o2, s2, n2) in zip(entries(exe, tex), entries(orig, tex), strict=True):
            assert n == n2
            if (tex, n) in edited:
                assert Image.open(io.BytesIO(new[o1:o1 + s1])).tobytes() == edited[tex, n].tobytes(), n
            else:
                assert new[o1:o1 + s1] == old[o2:o2 + s2], n
    (game / "tsu_han.exe").write_bytes(exe)  # first: if the game is running this fails before touching the rest
    for tex, blob in bins.items():
        (game / f"model/{tex}.bin").write_bytes(blob)
    # DPI aware, so Windows display scaling does not blur or shrink the game
    (game / MANIFEST).write_text('''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<assembly xmlns="urn:schemas-microsoft-com:asm.v1" manifestVersion="1.0">
  <application xmlns="urn:schemas-microsoft-com:asm.v3">
    <windowsSettings><dpiAware xmlns="http://schemas.microsoft.com/SMI/2005/WindowsSettings">true</dpiAware></windowsSettings>
  </application>
</assembly>
''')
    print(f"OK: {len(done)} images translated, exe patched, originals in {src}")

def main():
    args = sys.argv[1:]
    action = restore if "--restore" in args else patch
    game = find_game([a for a in args if a != "--restore"])
    try:
        action(game, game / "original_jp")
    except PermissionError as e:  # copy2 on Windows may leave filename empty
        sys.exit(f"Cannot write {e.filename or 'the game files'}. Close the game, or move it out of Program Files, and try again.")

if __name__ == "__main__":
    if getattr(sys, "frozen", False) and sys.stdin.isatty():  # OsakaPatch.exe: keep the window open after a double click
        code = 0
        try:
            main()
        except SystemExit as e:
            print(e)
            code = 1
        except Exception:
            traceback.print_exc()
            code = 1
        input("\nPress Enter to close.")
        sys.exit(code)
    main()
