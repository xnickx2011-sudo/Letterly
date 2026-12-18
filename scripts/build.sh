#!/bin/bash
set -euo pipefail
project_dir="$(cd "$(dirname "$0")/.." && pwd)"
app_dir="$project_dir/build/Letterly.app"
mkdir -p "$app_dir/Contents/MacOS" "$app_dir/Contents/Resources"
cp "$project_dir/Letterly.app/Contents/Info.plist" "$app_dir/Contents/Info.plist"
cp -R "$project_dir/Letterly.app/Contents/Resources/." "$app_dir/Contents/Resources/"
xcrun swiftc -target "$(uname -m)-apple-macosx14.0" -sdk "$(xcrun --show-sdk-path)" -module-cache-path "$project_dir/build/module-cache" "$project_dir/Letterly.swift" -o "$app_dir/Contents/MacOS/Letterly" -framework Cocoa -framework WebKit -framework Carbon
codesign --force --deep --sign - "$app_dir"
codesign --verify --deep --strict "$app_dir"
mkdir -p "$project_dir/dist"
ditto -c -k --sequesterRsrc --keepParent "$app_dir" "$project_dir/dist/Letterly-mac-$(uname -m).zip"
echo "Built: $app_dir"
