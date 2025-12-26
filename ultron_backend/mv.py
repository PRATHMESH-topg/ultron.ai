import pyautogui
import pytesseract
from PIL import Image
import speech_recognition as sr
import time

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def open_item(name):
    screenshot = pyautogui.screenshot()
    data = pytesseract.image_to_data(screenshot, output_type=pytesseract.Output.DICT)

    for i, text in enumerate(data['text']):
        if name.lower() in text.lower():
            x = data['left'][i] + data['width'][i] // 2
            y = data['top'][i] + data['height'][i] // 2
            pyautogui.click(x, y)
            print("Clicked on", name)
            return True
    return False

# if "open" in command:
#     item = command.replace("open", "").strip()
#     if not open_item(item):
#         print("Screen par nahi mila:", item)
