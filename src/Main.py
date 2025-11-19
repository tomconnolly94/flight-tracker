#!venv/bin/python

from dotenv import load_dotenv

load_dotenv()

import logging

logging.basicConfig()
logging.getLogger().setLevel(logging.INFO)

from Interfaces.EInkScreenInterface import writeRowsToDisplay, waitForInput


def main():

    # write inital data to screen
    writeRowsToDisplay({})
    while True:
        waitForInput()


if __name__ == "__main__":
    main()
