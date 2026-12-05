#!/usr/bin/env bash
set -euo pipefail
mode="${1:?host or android}"
sdk="${RUNNER_TEMP:?}/rexglue-sdk"
git clone --no-checkout https://github.com/rexglue/rexglue-sdk.git "$sdk"
git -C "$sdk" checkout 509ed5bffcffefbdf77ad7132db8dbc2dd570b32
git -C "$sdk" submodule update --init --recursive
if [[ "$mode" == android ]]; then
  ref=df129d75796c6ef7934f33967c1c63e78c87a771
  base="$RUNNER_TEMP/steel-reference"
  git init "$base"
  git -C "$base" remote add origin https://github.com/diogoteste45/ReCompiledSteel.git
  git -C "$base" fetch --depth=1 origin "$ref"
  git -C "$base" checkout FETCH_HEAD -- thirdparty/rexglue-android.patch LICENSE
  git -C "$sdk" apply --check "$base/thirdparty/rexglue-android.patch"
  git -C "$sdk" apply --whitespace=nowarn "$base/thirdparty/rexglue-android.patch"
elif [[ "$mode" != host ]]; then
  exit 2
fi
