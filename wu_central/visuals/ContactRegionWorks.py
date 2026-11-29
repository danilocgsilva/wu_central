from programatic_x.typed_dict.RegionSpanSize import RegionSpanSize
from programatic_x.named_tuples.Coordinate import Coordinate
from wu_central.visuals.ContactName import ContactName
from wu_central.visuals.ContactTime import ContactTime

class ContactRegionWorks:
    def __init__(self):
        self._contactName = ContactName()
        self._contactTime = ContactTime()
    
    @property
    def nextNormalContactMoveY(self) -> int:
        return 76

    @property
    def width(self) -> int:
        return 581

    def getTextRegionFromCenter(self, coordinate: Coordinate) -> RegionSpanSize:
        left = int(coordinate.x) - 10
        top = int(coordinate.y) - 25
        
        typed_region = RegionSpanSize(
            left=left,
            top=top,
            width=self._contactName.width,
            height=self._contactName.height
        )
        
        return typed_region

    def getTimeRegionFromCenter(self, coordinate: Coordinate) -> RegionSpanSize:
        left = int(coordinate.x) + self.width - 158
        top = int(coordinate.y) - 20
        
        typed_region = RegionSpanSize(
            left=left,
            top=top,
            width=self._contactTime.width,
            height=self._contactTime.height
        )
        
        return typed_region
