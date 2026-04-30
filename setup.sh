#!/bin/bash
# One-time setup for Pi OCR Reader

echo "Installing system packages..."
sudo apt update
sudo apt install tesseract-ocr espeak-ng -y

echo "Installing Python packages..."
pip install opencv-python pytesseract pillow

echo "Downloading Piper TTS..."
cd /home/ptn
wget https://github.com/rhasspy/piper/releases/latest/download/piper_arm64.tar.gz
tar -xzf piper_arm64.tar.gz

echo "Downloading voice model..."
mkdir -p /home/ptn/piper/voices
cd /home/ptn/piper/voices
wget https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/lessac/medium/en_US-lessac-medium.onnx
wget https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/lessac/medium/en_US-lessac-medium.onnx.json

echo "Setup complete! Run with: python3 ocr_reader.py"
