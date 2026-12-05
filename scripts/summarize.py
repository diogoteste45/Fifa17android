import pathlib, re, sys
log, generated, rc = sys.argv[1:]
s = pathlib.Path(log).read_text(errors="replace")
patterns = {"unresolved":r"unresolved|unresolved target", "missing_import":r"(missing|unimplemented|unresolved|unknown).{0,50}import|import.{0,50}(missing|unimplemented|unresolved|unknown)", "unsupported_ppc":r"(unsupported|unimplemented|unknown).{0,50}(instruction|opcode|ppc)", "errors":r"\berror\b", "warnings":r"\bwarning\b", "out_of_memory":r"out of memory|killed signal|cannot allocate memory", "disk":r"no space left on device", "undefined_reference":r"undefined reference|undefined symbol", "cmake_errors":r"cmake error"}
print("Exit status:", rc)
for name,p in patterns.items():
    print(name,":",sum(bool(re.search(p,line,re.I)) for line in s.splitlines()))
files=list(pathlib.Path(generated).rglob("*.cpp"))
print("Generated C++ units:",len(files))
print("Total C++ bytes:",sum(p.stat().st_size for p in files))
print("Largest C++ unit:",max((p.stat().st_size for p in files),default=0))
if files:
    print("Units >= 50 MB:",sum(p.stat().st_size>=50_000_000 for p in files))
