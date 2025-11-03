# #!venv/bin/python

import logging
import time
from PIL import Image,ImageDraw,ImageFont
import sys
import os
from waveshare_touch_epaper.touch_screen import GT1151, TouchEpaperException
from FlightDataInterface import extractData, requestFlightData

srcdir = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
sys.path.append(srcdir) # add srcdir to path so we can access lib
from lib import epd2in13_V3


logging.basicConfig(level=logging.DEBUG)
borderSize = 5
rowSpacing = 18
rowYPositions = list(range(borderSize, rowSpacing*6, rowSpacing))

def writeFlightDataToScreen():

    fakeFlightData = {
        "Origin: LHR - London Heathrow",
        "Destination: LAX - Los Angeles",
        "Flight No: LUY7812"
        "Heading: 270 deg"
    }
    writeRowsToScreen(fakeFlightData)
    


def writeRowsToScreen(rows):
        
    epd = epd2in13_V3.EPD()
    try:
        logging.info("init and Clear")
        epd.init()
        epd.Clear(0xFF)

        # Drawing on the image
        fontFile = os.path.join(srcdir, 'lib', 'Font.ttc')
        smallFont = ImageFont.truetype(fontFile, 12)
        largeFont = ImageFont.truetype(fontFile, 17)

        logging.info(f"Writing rows={rows} to screen")
        image = Image.new('1', (epd.height, epd.width), 255)  # 255: clear the frame
        draw = ImageDraw.Draw(image)
        draw.text((borderSize, rowYPositions[0]), f"Flight tracker!", font = largeFont, fill = 0)

        rowCounter = 1

        for row in rows:
            draw.text((borderSize, rowYPositions[rowCounter]), f"{row}", font = largeFont, fill = 0)
            rowCounter += 1

        draw.text((borderSize, rowYPositions[4]), f"Touch the screen to refresh", font = smallFont, fill = 0)

        logging.info(f"Finished writing")
        
        image = image.rotate(180) # rotate
        epd.display(epd.getbuffer(image))
                
    # except IOError as e:
    #     logging.error(e)
        
    except KeyboardInterrupt:    
        logging.info("ctrl + c:")
        epd.Clear(0xFF)
        epd2in13_V3.epdconfig.module_exit(cleanup=True)
        exit()

def makeRows():

    flightData = flights[0]

    rows = []
    row.append(f"Origin: {flightData["flightOriginCode"]} ({flightData["flightOriginName"]})")
    row.append(f"Origin: {flightData["flightDestinationCode"]} ({flightData["flightDestinationName"]})")
    row.append(f"Flight No: {flightData["flightNumber"]}")
    row.append(f"Heading: {flightData["heading"]})")
    return rows



def waitForTouch():

    try:
        while True:

            with GT1151() as gt:
                try:
                    x, y, s = gt.input()
                except TouchEpaperException as e:
                    logging.error('no touch detected during timeout, exit')
                    break
                else:
                    flights = extractData(requestFlightData())
                    if flights:
                        flightDataRows = makeRows(flights)
                        writeRowsToScreen(flightDataRows)
                    else:
                        writeRowsToScreen(["No flights overhead right now"])

    except KeyboardInterrupt:    
        logging.info("ctrl + c:")
        epd.Clear(0xFF)
        epd2in13_V3.epdconfig.module_exit(cleanup=True)
        exit()



def main():
    # write inital data to screen
    writeRowsToScreen({})
    while True:
        waitForTouch()
        time.sleep(60) # 1 min cool off period



if __name__ == "__main__":
    main()