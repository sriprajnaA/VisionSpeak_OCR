# Pi OCR Reader

An assistive OCR-based reading system built using Raspberry Pi and a USB camera that captures printed text and reads it aloud in real time.

---

## Why We Built This

This project was created as a lightweight assistive reading tool for converting printed text into speech using affordable hardware. The goal was to build a fully offline system that could run on a Raspberry Pi without relying on cloud APIs or internet access.

## Demo

> Point camera at text → Press SPACE → Pi reads it out loud

---

## Hardware

- Raspberry Pi 4B
- Quantron USB Camera
- External Speaker/audio output  

---

## Features

- Live camera preview
- Extracts text from images using Tesseract OCR
- Reads text out loud using Piper TTS (natural neural voice)
- Fully offline — no API keys or internet required

---

## Planned Improvements

- Better preprocessing for low-light and blurry images
- Multi-language OCR support
- Voice command activation
- Save extracted text to text files
- Adjustable speech speed
- Handwritten text recognition experiments

---

## Project Structure

```
pi-ocr-reader/
├── ocr_reader.py       # Main script
├── requirements.txt    # Python dependencies
├── setup.sh            # One-time setup script
└── README.md
```

---

## Installation

**1. Clone the repo on your Raspberry Pi:**

```bash
git clone https://github.com/sriprajnaA/VisionSpeak_OCR.git
cd VisionSpeak_OCR
```

**2. Run the setup script:**
```bash
bash setup.sh
```

Or manually:

```bash
# System packages
sudo apt install tesseract-ocr espeak-ng -y

# Python packages
pip install opencv-python pytesseract pillow

# Piper TTS
cd /home/ptn
wget https://github.com/rhasspy/piper/releases/latest/download/piper_arm64.tar.gz
tar -xzf piper_arm64.tar.gz

# Voice model
mkdir -p /home/ptn/piper/voices
cd /home/ptn/piper/voices
wget https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/lessac/medium/en_US-lessac-medium.onnx
wget https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/lessac/medium/en_US-lessac-medium.onnx.json
```

---

## Usage

```bash
python3 ocr_reader.py
```

| Key     | Action              |
|---------|---------------------|
| `SPACE` | Capture and read    |
| `Q`     | Quit                |

---

## Configuration

At the top of `ocr_reader.py` you can change:

| Variable        | Default                                        | Description                        |
|----------------|------------------------------------------------|------------------------------------|
| `CAMERA_INDEX` | `0`                                            | USB camera index (try 1 or 2 if 0 doesn't work) |
| `PIPER_PATH`   | `/home/ptn/piper/piper`                        | Path to Piper executable           |
| `VOICE_MODEL`  | `/home/ptn/piper/voices/en_US-lessac-medium.onnx` | Path to voice model             |

---

## Dependencies

| Package       | Purpose               |
|---------------|-----------------------|
| opencv-python | Camera capture        |
| pytesseract   | OCR engine (Python wrapper for Tesseract) |
| Pillow        | Image processing      |
| Piper TTS     | Neural text-to-speech |
| Tesseract     | OCR engine            |

---

## Troubleshooting

**Camera not opening:**
Change `CAMERA_INDEX` to `1` or `2` in the script.

**No text detected:**
Make sure the text is well-lit and in focus. Try changing `--psm 6` to `--psm 3` in the script for better results on mixed layouts.

**Piper not speaking:**
Test Piper manually:
```bash
echo "test" | /home/ptn/piper/piper --model /home/ptn/piper/voices/en_US-lessac-medium.onnx --output_raw | aplay -r 22050 -f S16_LE -t raw -
```

---
## Contributors
- **Sri Prajna** — Aerospace Engineering student 
- **Ganti Tejaswini** — Electronics and Communication Engineering student

## License

MIT License
