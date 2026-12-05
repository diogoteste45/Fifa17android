import pathlib,re,sys
log=pathlib.Path(sys.argv[1]).read_text(errors="replace")
exports=pathlib.Path(sys.argv[2]).read_text(errors="replace")
lines=log.splitlines()
symbols=set()
print("Native build diagnostic (compiler and linker metadata only):")
count=0
for line in lines:
    # Never print generated source lines or linker command lines.
    m=re.search(r"(?:ld\.lld:\s*error:\s*undefined symbol:|undefined reference to)\s*(.+)",line)
    if m:
        name=m.group(1).strip().strip("'"+chr(96))
        symbols.add(name)
        print("Missing symbol:",name[:300])
        count+=1
        continue
    if re.search(r"^\s*>>>\s+(?:referenced by|defined in)|(?:clang(?:\+\+)?: error:|fatal error:|CMake Error|ninja: build stopped)",line,re.I):
        print(line[:500]);count+=1
    elif re.search(r"(?::\d+:\d+: error:|ld\.lld: error:)",line):
        print(line[:500]);count+=1
    if count>=100:break
for name in sorted(symbols):
    print("Symbol exported by runtime:",name[:200], any(row.endswith(" "+name) for row in exports.splitlines()))
print("Native diagnostic entries:",count)
