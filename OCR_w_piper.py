#!/usr/bin/env python3
"""
OCR Reader for Raspberry Pi 4B + USB Camera
Press SPACE to capture -> reads text out loud
Press Q to quit

Install:
  sudo apt install tesseract-ocr -y
  pip install opencv-python pytesseract pillow
  (See Piper install instructions below)
"""

import cv2
import pytesseract
import subprocess
import tempfile
import os
from PIL import Image

CAMERA_INDEX = 0
PIPER_MODEL = "/home/pi/piper/models/en_US-lessac-medium.onnx"
PIPER_BIN   = "/home/pi/piper/piper"

def speak(text):
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
        wav_path = f.name
    try:
        # Pipe text into piper, save wav, play with aplay
        piper_proc = subprocess.run(
            [PIPER_BIN, "--model", PIPER_MODEL, "--output_file", wav_path],
            input=text.encode(),
            capture_output=True
        )
        if piper_proc.returncode == 0:
            subprocess.run(["aplay", "-q", wav_path])
        else:
            print("Piper error:", piper_proc.stderr.decode())
    finally:
        if os.path.exists(wav_path):
            os.remove(wav_path)

cap = cv2.VideoCapture(CAMERA_INDEX)
if not cap.isOpened():
    print("Camera not found. Try changing C
