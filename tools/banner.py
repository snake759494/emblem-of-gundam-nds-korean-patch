import struct
def crc(b):
    c=0xffff
    for x in b:
        c^=x
        for _ in range(8):c=(c>>1)^(0xA001 if c&1 else 0)
    return c
T='엠블렘 오브 건담\n반다이남코 게임스'
def patch(rom):
    b=bytearray(rom.iconBanner)
    for i in range(6):b[0x240+256*i:0x340+256*i]=T.encode('utf-16le').ljust(256,b'\0')
    struct.pack_into('<H',b,2,crc(b[0x20:0x840]));rom.iconBanner=bytes(b)
