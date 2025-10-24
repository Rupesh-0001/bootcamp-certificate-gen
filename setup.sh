#!/bin/bash
# Setup script for certificate generator

echo "Installing Python dependencies..."
pip install playwright --break-system-packages

echo "Installing Playwright browsers..."
playwright install chromium

echo "✓ Setup complete! You can now generate certificates."
echo ""
echo "Usage:"
echo "  python3 generate_certificate_html.py 'Student Name'"

