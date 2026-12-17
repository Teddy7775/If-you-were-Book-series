#!/usr/bin/env bash
# Installs the three fonts the generators expect at the hard-coded path
# /usr/share/fonts/truetype/artifacts/ (see compose.py / produce.py line 7).
# Source: the @expo-google-fonts npm packages, whose file names match.
set -euo pipefail
work=$(mktemp -d)
cd "$work"
npm pack -q @expo-google-fonts/inter @expo-google-fonts/barlow-condensed >/dev/null
for f in *.tgz; do tar xzf "$f" --one-top-level="${f%.tgz}"; done
dest=/usr/share/fonts/truetype/artifacts
mkdir -p "$dest/inter" "$dest/barlow-condensed"
cp expo-google-fonts-inter-*/package/400Regular/Inter_400Regular.ttf "$dest/inter/"
cp expo-google-fonts-inter-*/package/700Bold/Inter_700Bold.ttf "$dest/inter/"
cp expo-google-fonts-barlow-condensed-*/package/700Bold/BarlowCondensed_700Bold.ttf "$dest/barlow-condensed/"
rm -rf "$work"
echo "Fonts installed in $dest"
