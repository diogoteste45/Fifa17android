import pathlib, re, sys
# Keep branch/validation metadata, never dump instructions, XEX bytes or generated code.
ansi=re.compile(r"\x1b\[[0-?]*[ -/]*[@-~]")
seen=set()
for name in sys.argv[1:]:
    p=pathlib.Path(name)
    if not p.exists():
        print("Diagnostic file absent:",p.name)
        continue
    print("Diagnostic:",p.name,"bytes",p.stat().st_size)
    lines=ansi.sub("",p.read_text(errors="replace")).replace("\r","\n").splitlines()
    matched=[]
    for line in lines:
        if re.search(r"\b(?:failed|failure|validation|unresolved|UnresolvedCall|MissingJumpTable|JumpTargetOutOfBounds|DiscontinuousFunction|UnimplementedInsn|target not in any function|no CallEdge recorded|ANALYSIS ERRORS|Total: \d+ errors)\b",line,re.I):
            if len(line)>500: line=line[:500]+"..."
            if line not in seen:
                seen.add(line); matched.append(line)
    for line in matched[:100]: print(line)
    if len(matched)>100: print("Additional diagnostic lines:",len(matched)-100)
