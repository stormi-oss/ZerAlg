#!/bin/bash

# Exit immediately if a command exits with a non-zero status
set -e

echo "=== ZernovAlg PyInstaller macOS Build Script ==="

# 1. Check if PyInstaller is installed
if ! command -v pyinstaller &> /dev/null; then
    echo "⚠️ PyInstaller is not installed. Installing via pip3..."
    pip3 install pyinstaller
else
    echo "✅ PyInstaller is already installed."
fi

# 2. Check for optional application icon
ICON_FLAG=""
if [ -f "app_icon.icns" ]; then
    ICON_FLAG="--icon=app_icon.icns"
    echo "🎨 Found app_icon.icns, compiling with application icon."
else
    echo "ℹ️ No app_icon.icns found. Compiling with default icon. (Place app_icon.icns in the root directory to customize)."
fi

# 3. Clean up previous build outputs
echo "🧹 Cleaning previous build artifacts..."
rm -rf build dist

# 4. Compile application with PyInstaller
echo "🚀 Compiling ZernovAlg.app..."
pyinstaller --windowed \
            --name="ZernovAlg" \
            --add-data="data:data" \
            --add-data="fonts:fonts" \
            --noconfirm \
            $ICON_FLAG \
            main.py

echo "=== Build Completed Successfully ==="
echo "📦 standalone macOS application built in: dist/ZernovAlg.app"
