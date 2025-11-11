#!venv/bin/python

from Interfaces.EInkScreenInterface import writeRowsToScreen, waitForTouch


def main():
    # write inital data to screen
    writeRowsToScreen({})
    while True:
        waitForTouch()


if __name__=="__main__":
    main()