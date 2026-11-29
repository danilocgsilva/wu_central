import argparse
from wu_central.ScreenRead import ScreenRead
from programatic_x.typed_dict.RegionSpanSize import RegionSpanSize

def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Read text from a region of the screen."
    )
    parser.add_argument("left", nargs="?", type=int)
    parser.add_argument("top", nargs="?", type=int)
    parser.add_argument("width", nargs="?", type=int)
    parser.add_argument("height", nargs="?", type=int)
    parser.add_argument("language", nargs="?", default="eng")
    args = parser.parse_args()

    defaults = (380, 285, 100, 30)
    region = (args.left, args.top, args.width, args.height)
    return tuple(value if value is not None else defaults[index]
                 for index, value in enumerate(region)) + (args.language,)
        
if __name__ == "__main__":
    print('Type at the terminal: python .\\active_tests\\test_ScreenRead.py LEFT TOP WIDTH HEIGHT LANGUAGE')
    print('...')
    
    left, top, width, height, language = parse_arguments()
    screen_read = ScreenRead()
    regionSpanSize = RegionSpanSize(
        left=left,
        top=top,
        width=width,
        height=height
    )
    print(regionSpanSize)
    string_read = screen_read.readByRegionSpanSize(regionSpanSize, language)
    print(string_read)
