#!venv/bin/python


def parseStringToBool(input: str) -> bool:
    return input.lower() in ["true", "1", "t"]
