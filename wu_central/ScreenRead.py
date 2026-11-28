import mss
import pytesseract
from PIL import Image
from programatic_x.typed_dict.RegionSpanSize import RegionSpanSize
from programatic_x.ScreenHint import ScreenHint

class ScreenRead:
    def read(self):
        pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

        with mss.mss() as sct:
            region_dict = RegionSpanSize(
                380,
                285,
                100,
                30
            )
            
            left, top, width, height = \
                region_dict["left"], region_dict["top"], region_dict["width"], region_dict["height"]
            
            shot = sct.grab({
                "left": left,
                "top": top,
                "width": width,
                "height": height
            })
            img = Image.frombytes("RGB", shot.size, shot.bgra, "raw", "BGRX")

        string_read = pytesseract.image_to_string(img, lang="eng")
        print(string_read)  # "por" for Portuguese, "por+eng" for both
        
screen_read = ScreenRead()
screen_read.read()
