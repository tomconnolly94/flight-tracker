#!/usr/bin/env python

# import epd2in13b
import time
# import Image
# import ImageDraw
# import ImageFont


from PIL import Image, ImageDraw, ImageFont
from waveshare_touch_epaper.epaper_display import EPD2in13, EpaperException
from waveshare_touch_epaper.touch_screen import GT1151, TouchEpaperException

def main():

    with GT1151() as gt, EPD2in13() as epd:
        # epd = epd2in13b.EPD()
        # epd.init(epd.lut_full_update)

        # Clear display
        image = Image.new('1', (EPD2in13.WIDTH, EPD2in13.HEIGHT), 255)  # 255: clear the frame
        #    image = Image.new('1', (epd2in13b.EPD_HEIGHT, epd2in13b.EPD_WIDTH), 255)  # 255: clear the frame
        draw = ImageDraw.Draw(image)

        # Create new image with some text
        # myfont12 = ImageFont.truetype('/usr/share/fonts/truetype/freefont/FreeMonoBold.ttf', 12)

        draw.text((0, 0), time.strftime('%H:%M:%S'), fill = 0)
        draw.text((0, 20), time.strftime('%d/%m/%Y'), fill = 0)

        # Show new created image rated by 90 degrees
    #    epd.clear_frame_memory(0xFF)
    #    epd.set_frame_memory(image.rotate(90), 0, 0)
    #    epd.display_frame()

        img = image.rotate(90,expand=True)
        epd.set_frame_memory(img, 0, 0)
        epd.display_frame()
        epd.set_frame_memory(img, 0, 0)
        epd.display_frame()

if __name__ == '__main__':
    main()