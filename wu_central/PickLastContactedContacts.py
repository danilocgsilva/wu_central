from programatic_x.Image import Image
import pyautogui
from datetime import datetime
from pathlib import Path
from typing import Dict, List
from programatic_x.named_tuples.Coordinate import Coordinate
from programatic_x.named_tuples.XYsize import XYsize
from programatic_x.typed_dict.RegionSpanSize import RegionSpanSize
from wu_central.enums.MovingTemplate import MovingTemplate
from wu_central.typed_dict.Template import Template
from programatic_x.ScreenHint import ScreenHint
from wu_central.exception.WhatsAppWindowDesktopNotFound import WhatsAppWindowDesktopNotFound
from wu_central.ContactRegionWorks import ContactRegionWorks
from programatic_x.ScreenRead import ScreenRead

class PickLastContactedContacts:
    def __init__(self):
        self._contactRegionWorks = ContactRegionWorks()
    
    def pick(self, lasting_contact_name: str):
        valid_center_size = self.getSingleValidCenter()
            
        image_name, center_size_scale = next(iter(valid_center_size.items()))
        scale = center_size_scale[2]
        center_found = center_size_scale[0]

        template = MovingTemplate.SLIM.value
        center_to_first_contact = self._moveToFirstContact(scale, center_found, template)

        for contact_index in range(4):
            contact_center = Coordinate(
                x=center_to_first_contact.x,
                y=center_to_first_contact.y + contact_index * 76
            )
            self._contactPrintScreen(contact_center, template)
            region_span_size = self._calculateContactTextRegion(contact_center)
            screen_read = ScreenRead()
            result_read = screen_read.readByRegionSpanSize(region_span_size, "por")
            print(result_read)
            
    def seeOpennedWhatsApp(self):
        wu_images = [
            ("WhatsApp_1.5x_window_icon.png", 1.5),
            ("WhatsApp_dark_1.5x_window_icon.png", 1.5),
            ("WhatsApp_1x_window_icon.png", 1.0),
            ("wu_web_dark_1x.png", 1.0),
            ("wu_web_dark_poured_1x.png", 1.0)
        ]

        confidence = 0.9
        image_instance = Image()
        results: Dict[str, tuple[List[Coordinate], List[XYsize], float]] = {}
        
        for icon_imagem_string, scale in wu_images:
            detected_centers = image_instance.get_centers(
                icon_imagem_string, 
                confidence, 
                "wu_central", 
                "assets"
            )
            centers = [
                Coordinate(center[0], center[1])
                for center in detected_centers
            ]
            image_name = icon_imagem_string.split('.')[0]
            dimensions = image_instance.get_dimensions()
            results[image_name] = (centers, dimensions, scale)
        
        return results
    
    def getSingleValidCenter(self):
        centers_and_sizes = self.seeOpennedWhatsApp()
        valid_center_size = self._filterImageIconWindowCenter(centers_and_sizes)

        if not valid_center_size:
            raise WhatsAppWindowDesktopNotFound("No valid image center and size were found.")
        
        return valid_center_size

    def _filterImageIconWindowCenter(
        self,
        results: Dict[str, tuple[List[Coordinate], List[XYsize], float]]
    ) -> Dict[str, tuple[Coordinate, XYsize, float]]:
        return {
            image_name: (coordinates[0], dimensions[0], scale)
            for image_name, (coordinates, dimensions, scale) in results.items()
            if coordinates and dimensions
        }
            
    def _moveToFirstContact(
        self, 
        scale: float, 
        center_origin_position: Coordinate, 
        template_value: Template
    ) -> Coordinate:        
        move_x = template_value["center_reference"][0] * scale
        move_y = template_value["center_reference"][1] * scale

        new_x_position = center_origin_position.x + move_x
        new_y_position = center_origin_position.y + move_y

        pyautogui.moveTo(new_x_position, new_y_position, 1)
        return Coordinate(x = new_x_position, y = new_y_position)

    def _contactPrintScreen(
            self, 
            center: Coordinate,
            template: Template
        ) -> Path:

        pyautogui.moveTo(center.x, center.y, 0.5)
        
        print_screens_path = Path("print_screens")
        print_screens_path.mkdir(exist_ok=True)

        to_left = template["move_all_directions"]["to_left"]
        to_top = template["move_all_directions"]["to_up"]
        to_right = template["move_all_directions"]["to_right"]
        to_bottom = template["move_all_directions"]["to_bottom"]

        timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        screenshot_path = print_screens_path / f"{timestamp}.png"
        suffix = 1
        while screenshot_path.exists():
            screenshot_path = print_screens_path / f"{timestamp}-{suffix:03d}.png"
            suffix += 1

        region = (int(center.x - to_left), int(center.y - to_top), to_left + to_right, to_top + to_bottom)
        typed_region = RegionSpanSize(
            left=region[0],
            top=region[1],
            width=region[2],
            height=region[3]
        )
        
        ScreenHint.showRectangularRegion(typed_region)
        
        pyautogui.screenshot(region=region).save(screenshot_path)
        print(f"Screenshot saved to: {screenshot_path}")
        return screenshot_path
    
    def _calculateContactTextRegion(self, coordinate: Coordinate) -> RegionSpanSize:
        left = int(coordinate.x) - 10
        top = int(coordinate.y) - 25
        
        typed_region = RegionSpanSize(
            left=left,
            top=top,
            width=self.contactRegionWorks.contactNameWidth,
            height=self.contactRegionWorks.contactNameHeight
        )
        
        ScreenHint.showRectangularRegion(typed_region)
        return typed_region
