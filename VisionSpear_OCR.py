#!/usr/bin/env python3
"""
OCR Reader for Raspberry Pi 4B + USB Camera
Press SPACE to capture -> reads text out loud
Press Q to quit
 
Install:
  sudo apt install tesseract-ocr espeak-ng -y
  pip install opencv-python pytesseract pillow
"""
 
import cv2
import pytesseract
import subprocess
from PIL import Image
 
CAMERA_INDEX = 0
 
def speak(text):
    subprocess.run(['espeak-ng', '-s', '140', text])
 
cap = cv2.VideoCapture(CAMERA_INDEX)
if not cap.isOpened():
    print("Camera not found. Try changing CAMERA_INDEX to 1 or 2.")
    exit()
 
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
 
print("Ready! SPACE = Scan | Q = Quit")
speak("Ready. Press space to scan text.")
 
while True:
    ret, frame = cap.read()
    if not ret:
        continue
 
    cv2.putText(frame, "SPACE: Scan Text | Q: Quit",
                (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
    cv2.imshow("OCR Reader", frame)
 
    key = cv2.waitKey(1) & 0xFF
 
    if key == ord('q'):
        speak("Goodbye!")
        break
 
    if key == ord(' '):
        print("Capturing...")
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        pil_img = Image.fromarray(rgb)
        text = pytesseract.image_to_string(pil_img, config='--psm 6').strip()
 
        if text:
            print("Found: " + text)
            speak(text)
        else:
            print("No text found.")
            speak("No text found. Please try again.")
 
cap.release()
cv2.destroyAllWindows()