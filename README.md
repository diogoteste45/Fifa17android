# FIFA17Recomp Android
Experimental source-only Xbox 360 → Android ARM64 project. Not a playable port yet.
Target: Snapdragon 685 / Adreno 610; Android 13+, package org.fifa17recomp.android.
ReXGlue 0.10.0-dev, commit 509ed5bffcffefbdf77ad7132db8dbc2dd570b32.
Use ReXGlue's matching AOT generator, not incompatible XenonRecomp output.
Public CI builds open-source Android SDK only. Private CI may process the owner's legally obtained XEX from assets-v1; never publish game files or generated code. Do not upload XEX while public.
## References
- https://github.com/rexglue/rexglue-sdk (BSD-3-Clause), PPC generator, kernel, graphics, VFS.
- https://github.com/hedge-dev/XenonRecomp (MIT), analysis reference.
- https://github.com/hedge-dev/UnleashedRecomp (GPL-3.0), pipeline reference.
- https://github.com/xenia-project/xenia and https://github.com/xenia-canary/xenia-canary (BSD-3-Clause), kernel and GPU reference.
- https://github.com/diogoteste45/ReCompiledSteel (GPL-3.0), pinned Android SDK patch and build reference. Preserve patch notices and license.
- https://github.com/Chrs2324/FIFA10Recomp, FIFA-specific research reference.
- https://github.com/dfdx047/Zandatsu, Android profiling reference.
- https://github.com/bylaws/libadrenotools, custom driver loading reference.
- https://gitlab.freedesktop.org/mesa/mesa, Turnip source.
## CI
build.yml compiles the open Android SDK. recomp.yml runs ReXGlue codegen only in a private repository. No game APK is produced at this stage.
The SDK patch's proven minimum is API 30; target handset is API 33+. API 29 needs separate compatibility verification.
Do not use addresses from other games. Derive hooks and imports from the exact FIFA 17 executable.
