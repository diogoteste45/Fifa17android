#!/usr/bin/env bash
set -euo pipefail
BT="$ANDROID_HOME/build-tools/35.0.0"
JAR="$ANDROID_HOME/platforms/android-35/android.jar"
NDK="$ANDROID_HOME/ndk/29.0.14206865"
WORK=build/apk
mkdir -p "$WORK"/{classes,dex,pkg/lib/arm64-v8a}
"$BT/aapt2" link -I "$JAR" --manifest android/AndroidManifest.xml -o "$WORK/base.apk"
find android/java "$RUNNER_TEMP/rexglue-sdk/thirdparty/sdl3/android-project/app/src/main/java" -name '*.java' > "$WORK/java.txt"
javac -source 17 -target 17 -classpath "$JAR" -d "$WORK/classes" @"$WORK/java.txt"
find "$WORK/classes" -name '*.class' > "$WORK/classes.txt"
"$BT/d8" --min-api 30 --lib "$JAR" --output "$WORK/dex" @"$WORK/classes.txt"
cp "$WORK/dex"/classes*.dex "$WORK/pkg/"
cp build/android/libmain.so "$RUNNER_TEMP/sdk/lib/librexruntime.so" "$WORK/pkg/lib/arm64-v8a/"
cp "$NDK/toolchains/llvm/prebuilt/linux-x86_64/sysroot/usr/lib/aarch64-linux-android/libc++_shared.so" "$WORK/pkg/lib/arm64-v8a/"
find build/android -maxdepth 1 -name '*xenos*.so' -exec cp {} "$WORK/pkg/lib/arm64-v8a/" \;
cp "$WORK/base.apk" "$WORK/unsigned.apk"
(cd "$WORK/pkg"; zip -q -r ../unsigned.apk .)
"$BT/zipalign" -f -P 16 4 "$WORK/unsigned.apk" "$WORK/aligned.apk"
keytool -genkeypair -keystore "$RUNNER_TEMP/test.jks" -alias debug -storepass android -keypass android -keyalg RSA -keysize 2048 -validity 10000 -dname CN=FIFA17-Test
"$BT/apksigner" sign --ks "$RUNNER_TEMP/test.jks" --ks-pass pass:android --key-pass pass:android --out "$WORK/fifa17-debug.apk" "$WORK/aligned.apk"
"$BT/apksigner" verify "$WORK/fifa17-debug.apk"
