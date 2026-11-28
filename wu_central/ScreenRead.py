import mss
import pytesseract
from PIL import Image
from programatic_x.typed_dict.RegionSpanSize import RegionSpanSize
from programatic_x.ScreenHint import ScreenHint

class ScreenRead:
    def read(self, left=380, top=285, width=100, height=30, lang="eng") -> str:
        pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

        with mss.mss() as sct:           
            region_dict = RegionSpanSize({
                "left": left,
                "top": top,
                "width": width,
                "height": height
            })
            
            screen_hint = ScreenHint()
            screen_hint.blinkRegion(region_dict)
            
            left, top, width, height = \
                region_dict["left"], region_dict["top"], region_dict["width"], region_dict["height"]
            
            shot = sct.grab({
                "left": left,
                "top": top,
                "width": width,
                "height": height
            })
            img = Image.frombytes("RGB", shot.size, shot.bgra, "raw", "BGRX")

        string_read = pytesseract.image_to_string(img, lang=lang)
        return string_read
