import pathlib,sys
p=pathlib.Path(sys.argv[1])/"src/system/gpu_plugin_loader.cpp"
s=p.read_text()
old="  auto path = rex::filesystem::GetExecutableFolder() / PluginFileName(name);"
new="""  auto path = rex::filesystem::GetExecutableFolder() / PluginFileName(name);
#if defined(__ANDROID__)
  if (const char* native_dir = std::getenv("FIFA17_NATIVE_LIB_DIR"); native_dir && *native_dir) {
    path = std::filesystem::path(native_dir) / PluginFileName(name);
  }
#endif"""
if old not in s: raise SystemExit("Unexpected GPU loader source")
p.write_text(s.replace("#include <filesystem>","#include <filesystem>\n#include <cstdlib>",1).replace(old,new,1))
