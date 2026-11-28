from programatic_x.ScreenHint import ScreenHint
from programatic_x.typed_dict.RegionSpanSize import RegionSpanSize
from time import sleep
import sys

DEFAULT_REGION = (50, 50, 300, 100)

def main():
    region = DEFAULT_REGION

    if len(sys.argv) >= 5:
        try:
            region = tuple(int(argument) for argument in sys.argv[1:5])
        except ValueError:
            region = DEFAULT_REGION
            
    typed_region = RegionSpanSize(
        left=region[0],
        top=region[1],
        width=region[2],
        height=region[3]
    )

    screen_hint = ScreenHint()

    for contact_index in range(4):
        screen_hint.showRectangularRegion(typed_region)
        sleep(0.2)

if __name__ == "__main__":
    main()
