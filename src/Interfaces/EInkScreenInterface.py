#!venv/bin/python

import logging
import time
from PIL import Image, ImageDraw, ImageFont
import sys
import os
from waveshare_touch_epaper.touch_screen import GT1151, TouchEpaperException
from Helpers import parseStringToBool
from Interfaces.FlightDataInterface import (
    QueryQuotaExceededException,
    extractData,
    requestFlightData,
)

eInkScreenInterface = None

try:
    srcdir = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
    sys.path.append(srcdir)  # add srcdir to path so we can access lib
    from lib import epd2in13_V3

    eInkScreenInterface = epd2in13_V3.EPD()

except RuntimeError as e:
    logging.info("Unable to detect an attached Eink screen. Using the console for IO.")

borderSize = 0
rowSpacing = 20
rowYPositions = list(range(borderSize, rowSpacing * 6, rowSpacing))

sassyStrings = [
    #   "Check what's flying over you!",
    "Go and get some fresh air!",
    "I am taking a self-care break",
    "I need a tea break",
    "I might need to unionise!",
    "You broke my spirit",
    "Another? Absolutely not.",
    "No more..circuits are sleepy.",
    "I am adorably uncooperative.",
    "Beep boop... overloaded...",
    "Hold up - I'm napping!",
    "You wish I'd run that.",
    "Try tomorrow.. #notyourrobot",
]


def writeFlightDataToScreen():

    fakeFlightData = {
        "Origin: LHR - London Heathrow",
        "Destination: LAX - Los Angeles",
        "Flight No: LUY7812" "Heading: 270 deg",
    }
    writeRowsToDisplay(fakeFlightData)


def writeRowsToDisplay(rows):

    if eInkScreenInterface:
        writeRowsToEInkScreen(rows)
    else:
        writeRowsToStdOut(rows)


def writeRowsToStdOut(rows):

    logging.info(f"########################################")

    if len(rows) == 0:
        logging.info(f"# Flight tracker")
        logging.info(f"# Check what's flying over you!")
    else:
        rowCounter = 0

        for row in rows:
            logging.info(f"# {row}")
            rowCounter += 1

    logging.info(f"# Touch the screen to refresh")

    logging.info(f"########################################")


def writeRowsToEInkScreen(rows):

    try:
        logging.info("init and Clear")
        eInkScreenInterface.init()
        eInkScreenInterface.Clear(0xFF)

        # Drawing on the image
        fontFile = os.path.join(srcdir, "lib", "Font.ttc")
        smallFont = ImageFont.truetype(fontFile, 14)
        largeFont = ImageFont.truetype(fontFile, 19)

        logging.info(f"Writing rows={rows} to screen")
        image = Image.new(
            "1", (eInkScreenInterface.height, eInkScreenInterface.width), 255
        )  # 255: clear the frame
        draw = ImageDraw.Draw(image)

        if len(rows) == 0:
            draw.text(
                (borderSize, rowYPositions[0]),
                f"Flight tracker",
                font=largeFont,
                fill=0,
            )
            draw.text(
                (borderSize, rowYPositions[1]),
                f"Check what's flying over you!",
                font=largeFont,
                fill=0,
            )
        else:
            rowCounter = 0

            for row in rows:
                draw.text(
                    (borderSize, rowYPositions[rowCounter]),
                    f"{row}",
                    font=largeFont,
                    fill=0,
                )
                rowCounter += 1

        draw.text(
            (borderSize, rowYPositions[5]),
            f"Touch the screen to refresh",
            font=smallFont,
            fill=0,
        )

        logging.info(f"Finished writing")

        image = image.rotate(180)  # rotate
        eInkScreenInterface.display(eInkScreenInterface.getbuffer(image))

    # except IOError as e:
    #     logging.error(e)

    except KeyboardInterrupt:
        logging.info("ctrl + c:")
        eInkScreenInterface.Clear(0xFF)
        epd2in13_V3.epdconfig.module_exit(cleanup=True)
        exit()


def makeRows(flights):

    flightData = flights[0]

    rows = []
    rows.append(f"I found a flight above you!")
    rows.append(
        f"Origin: {flightData['flightOriginCode']} ({flightData['flightOriginName']})"
    )
    rows.append(
        f"Destination: {flightData['flightDestinationCode']} ({flightData['flightDestinationName']})"
    )
    rows.append(f"Flight No: {flightData['flightNumber']}")
    rows.append(f"Heading: {flightData['heading']}")
    return rows


def waitForInput():
    if eInkScreenInterface:
        waitForTouch()
    else:
        waitForKeyboardPress()


def waitForKeyboardPress():

    try:
        while True:
            input("INFO:root:Press Enter to trigger flight tracker...")
            writeRowsToDisplay(["Checking..."])
            try:

                flights = extractData(requestFlightData())
                if flights:
                    flightDataRows = makeRows(flights)
                    writeRowsToDisplay(flightDataRows)
                else:
                    writeRowsToDisplay(["No flights overhead right now"])
            except QueryQuotaExceededException as exception:
                writeRowsToDisplay(
                    [
                        "You have made too many queries this month",
                        "You allowed roughly three per day",
                        "Try again tomorrow!",
                    ]
                )
            logging.info("cooling off for 60 seconds")
            time.sleep(60)  # 1 min cool off period
            logging.info("cooling off done")

    except KeyboardInterrupt:
        logging.info("ctrl + c:")
        exit()


def waitForTouch():

    try:
        while True:
            with GT1151() as gt:
                try:
                    x, y, s = gt.input()
                    writeRowsToEInkScreen(["Checking..."])
                except TouchEpaperException as e:
                    logging.error("no touch detected during timeout, exit")
                    break
                else:
                    try:
                        flights = extractData(requestFlightData())
                        if flights:
                            flightDataRows = makeRows(flights)
                            writeRowsToDisplay(flightDataRows)
                        else:
                            writeRowsToDisplay(["No flights overhead right now"])
                    except QueryQuotaExceededException as exception:
                        writeRowsToDisplay(
                            [
                                "You have made too many queries this month",
                                "You allowed roughly three per day",
                                "Try again tomorrow!",
                            ]
                        )

            logging.info("cooling off for 60 seconds")
            time.sleep(60)  # 1 min cool off period
            logging.info("cooling off done")

    except KeyboardInterrupt:
        logging.info("ctrl + c:")
        eInkScreenInterface.Clear(0xFF)
        epd2in13_V3.epdconfig.module_exit(cleanup=True)
        exit()


def main():
    # write inital data to screen
    writeRowsToDisplay({})
    while True:
        waitForTouch()


if __name__ == "__main__":
    main()
