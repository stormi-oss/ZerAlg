#!/bin/bash

# Exit on error
set -e

echo "=== ZernovAlg macOS DMG Packaging Script ==="

# Check if the app bundle exists
APP_PATH="dist/ZernovAlg.app"
if [ ! -d "$APP_PATH" ]; then
    echo "❌ Error: $APP_PATH not found. Please run build.sh first to compile the application."
    exit 1
fi

DMG_NAME="ZernovAlg.dmg"
DMG_PATH="dist/$DMG_NAME"

# Clean up previous DMG
if [ -f "$DMG_PATH" ]; then
    echo "🧹 Cleaning previous DMG..."
    rm -f "$DMG_PATH"
fi

echo "📦 Packaging ZernovAlg.app into $DMG_PATH..."

# Create the DMG using hdiutil
hdiutil create \
    -volname "ZernovAlg Installer" \
    -srcfolder "$APP_PATH" \
    -ov \
    -format UDZO \
    "$DMG_PATH"

echo "=== DMG Packaging Completed Successfully ==="
echo "💾 macOS disk image available at: $DMG_PATH"
