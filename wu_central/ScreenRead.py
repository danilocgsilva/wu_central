import mss
import pytesseract
from PIL import Image
from programatic_x.typed_dict.RegionSpanSize import RegionSpanSize
from programatic_x.ScreenHint import ScreenHint

class ScreenRead:
    def readByDirectValues(self, left=380, top=285, width=100, height=30, lang="eng") -> str:
        region_dict = RegionSpanSize({
            "left": left,
            "top": top,
            "width": width,
            "height": height
        })
        
        return self.readByRegionSpanSize(region_dict, lang)
    
    def readByRegionSpanSize(self, regionSpanSize: RegionSpanSize, lang="eng"):
        pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
        
        with mss.mss() as sct:           
            screen_hint = ScreenHint()
            screen_hint.blinkRegion(regionSpanSize)
            
            left, top, width, height = \
                regionSpanSize["left"], regionSpanSize["top"], regionSpanSize["width"], regionSpanSize["height"]
            
            shot = sct.grab({
                "left": left,
                "top": top,
                "width": width,
                "height": height
            })
            img = Image.frombytes("RGB", shot.size, shot.bgra, "raw", "BGRX")

        string_read = pytesseract.image_to_string(img, lang=lang)
        return string_read
