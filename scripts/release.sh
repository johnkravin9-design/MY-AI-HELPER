#!/bin/bash
set -e

echo "[INFO] Building release..."
git add .
git commit -m "Release"
git push origin main

echo "[INFO] Tagged version:"
VERSION=$(date +%Y.%m.%d-%H%M)
git tag -a "v$VERSION" -m "Release $VERSION"
git push origin "v$VERSION"

echo "[INFO] Release complete!"
