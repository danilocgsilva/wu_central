import mss
import pytesseract
from PIL import Image

class ScreenRead:
    def read(self):
        # Needed only if Tesseract is not on your PATH
        pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

        with mss.mss() as sct:
            shot = sct.grab(sct.monitors[1])
            img = Image.frombytes("RGB", shot.size, shot.bgra, "raw", "BGRX")

        print(pytesseract.image_to_string(img, lang="eng"))  # "por" for Portuguese, "por+eng" for both
        
screen_read = ScreenRead()
screen_read.read()
