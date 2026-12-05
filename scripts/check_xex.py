import pathlib, struct, sys, hashlib
p = pathlib.Path(sys.argv[1])
with p.open("rb") as f:
    header = f.read(24)
if len(header) != 24 or header[:4] != b"XEX2":
    raise SystemExit("Invalid XEX2 header")
_, flags, pe_offset, reserved, security_offset, count = struct.unpack(">4s5I", header)
size = p.stat().st_size
if pe_offset >= size or security_offset >= size or count > (size - 24) // 8:
    raise SystemExit("Invalid XEX offsets")
with p.open("rb") as f:
    digest = hashlib.file_digest(f, "sha256").hexdigest()
print("XEX2 header validated; SHA256:", digest)
print("Bytes:", size, "Optional headers:", count)
