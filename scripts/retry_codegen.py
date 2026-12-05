import pathlib, re, subprocess, sys, tomllib
compiler=pathlib.Path(sys.argv[1])
root=pathlib.Path.cwd()
logs=root/"build/diagnostics"
logs.mkdir(parents=True,exist_ok=True)
hints=root/"config/function_seeds.toml"
table=tomllib.loads(hints.read_text())["functions"]
seen={int(k,16) for k in table}
# Only retry genuine direct branches that the strict validator identified.
# Do not guess function extents, ignore errors, or synthesize PPC implementations.
pattern=re.compile(r"0x([0-9A-Fa-f]{8}) from 0x([0-9A-Fa-f]{8}): (?:b|bl) 0x\1 from 0x\2 - target not in any function",re.I)
for attempt in range(1,5):
    log=logs/f"round-{attempt}.log"
    detailed=logs/f"round-{attempt}-sdk.log"
    print(f"Strict AOT round {attempt}, candidate entry points {len(seen)}",flush=True)
    with log.open("w") as output:
        rc=subprocess.run([str(compiler),"--log-level","info","--log-file",str(detailed),"codegen","config.toml"],stdout=output,stderr=subprocess.STDOUT).returncode
    subprocess.run([sys.executable,"scripts/summarize.py",str(log),"generated",str(rc)],check=True)
    if rc==0:
        if not (root/"generated/default_final/sources.cmake").is_file():
            raise SystemExit("Codegen reported success but sources.cmake is absent")
        print("Strict analysis and codegen passed",flush=True)
        sys.exit(0)
    subprocess.run([sys.executable,"scripts/report_validation.py",str(log),str(detailed)],check=True)
    raw=log.read_text(errors="replace")
    if detailed.exists(): raw+="\n"+detailed.read_text(errors="replace")
    found={int(a,16) for a,b in pattern.findall(raw)}
    # Aligned targets within the known executable image address neighborhood;
    # exact function boundaries are left to ReXGlue discovery and validation.
    new={a for a in found-seen if a%4==0 and 0x82000000<=a<0x84000000}
    if not new or len(new)>128 or attempt==4:
        print("Stopping: no new bounded candidates, too many, or retry limit reached.",flush=True)
        sys.exit(rc if rc>0 else 1)
    with hints.open("a") as h:
        for a in sorted(new):
            h.write(f'"0x{a:08X}" = {{}}\n')
    seen.update(new)
    print(f"Added {len(new)} provisional entry points; rechecking strict graph",flush=True)
