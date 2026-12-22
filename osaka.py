"""Osaka Simulator container access. Tables of {offset,size,name*} live in tsu_han.exe .rdata; data is XORed with a 4-byte key."""
import struct
BASE = 0x400000  # raw offset == RVA in this exe
# texture bin -> (table raw offset, key)
TEX = {"texture00": (0xE3720, 0x83D9DB43), "texture01": (0xE38B8, 0xFE6725D1), "texture02": (0xE3E98, 0x75893254),
       "texture03": (0xE3EC0, 0x323D47A5), "texture04": (0xE3F38, 0x98D57FFC)}

def xor(data, key):
    n = len(data)
    k = (struct.pack("<I", key) * (n // 4 + 1))[:n]
    return (int.from_bytes(data, "little") ^ int.from_bytes(k, "little")).to_bytes(n, "little")

def entries(exe, name):
    t = TEX[name][0]
    while True:
        off, size, p = struct.unpack_from("<III", exe, t)
        if not p: return
        p -= BASE
        yield t, off, size, exe[p:exe.index(b"\0", p)].decode()
        t += 12
