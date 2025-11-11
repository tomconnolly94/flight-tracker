#!venv/bin/python

from dotenv import load_dotenv 
load_dotenv() 
from Interfaces.EInkScreenInterface import writeRowsToDisplay, waitForInput

def main():
    # write inital data to screen
    writeRowsToDisplay({})
    while True:
        waitForInput()


if __name__=="__main__":
    main()