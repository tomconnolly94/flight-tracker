#!venv/bin/python

from dotenv import load_dotenv

load_dotenv()
import logging
from Interfaces.EInkScreenInterface import writeRowsToDisplay, waitForInput


def main():
    logging.basicConfig()
    logging.getLogger().setLevel(logging.INFO)

    # write inital data to screen
    writeRowsToDisplay({})
    while True:
        waitForInput()


if __name__ == "__main__":
    main()
