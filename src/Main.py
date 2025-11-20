#!venv/bin/python

from dotenv import load_dotenv

load_dotenv()

import logging

logging.basicConfig()
logging.getLogger().setLevel(logging.INFO)

from Interfaces.EInkScreenInterface import (
    writeRowsToDisplay,
    mainLoop,
    TOUCH_TO_REFRESH_TEXT,
)


def main():

    # write inital data to screen
    writeRowsToDisplay({}, TOUCH_TO_REFRESH_TEXT)
    while True:
        mainLoop()


if __name__ == "__main__":
    main()
