#!/usr/bin/env bash
# Run once on your own computer: downloads the original images from your Wix site.
set -e
cd "$(dirname "$0")"
mkdir -p images
[ -f "images/home.jpg" ] || curl -fL -o "images/home.jpg" "https://static.wixstatic.com/media/0ca9e1_1393f49a214b4d03b44c55de2e6ab859f000.jpg"
[ -f "images/logo.jpg" ] || curl -fL -o "images/logo.jpg" "https://static.wixstatic.com/media/0ca9e1_5b58129847754033835959a877ea7d54~mv2.jpg"
echo "Done."
