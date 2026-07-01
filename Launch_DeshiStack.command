#!/bin/bash
# DeshiStack One-Click Launcher for Mac
cd "$(dirname "$0")"
echo "-----------------------------------------------"
echo "🇧🇩 DeshiStack: Business Suite is Starting..."
echo "-----------------------------------------------"

# Ensure Python3 is used
PYTHON_BIN=$(which python3)

if [ -z "$PYTHON_BIN" ]; then
    echo "Error: Python 3 is not installed. Please install it from python.org"
    exit 1
fi

echo "Step 1: Checking for required libraries..."
$PYTHON_BIN -m pip install streamlit pandas fpdf --quiet

echo "Step 2: Launching your Web Software..."
echo "Please wait, your browser will open automatically."
$PYTHON_BIN -m streamlit run webapp.py
