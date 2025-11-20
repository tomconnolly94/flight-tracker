#!venv/bin/python

# external imports
import requests
import os
import logging
from datetime import datetime
import calendar
import json

# internal imports
from Interfaces.LocationInterface import getZoneParameters

# constants
apiKey = os.getenv("FLIGHTAWARE_API_KEY") or "AUkGcZRGSCD13f212FabcGiVvh19uAOG"
apiUrl = "https://aeroapi.flightaware.com/aeroapi/"
payload = {"max_pages": 2}
auth_header = {"x-apikey": apiKey}

testMode = False


class QueryQuotaExceededException(Exception):
    pass


def getAccountData():
    return json.loads(
        makeFlightAwareUrlRequest(f"account/usage", {})._content.decode("utf-8")
    )


def flightQueryIsNotAllowed():

    now = datetime.now()
    daysSinceStartOfMonth = int(now.day)
    accountData = getAccountData()
    callsMadeThisMonth = accountData["total_successful_calls"]
    numDaysInCurrentMonth = calendar.monthrange(now.year, now.month)[1]
    numberOfCallsAllowedByToday = (daysSinceStartOfMonth / numDaysInCurrentMonth) * 100
    logStringModifier = (
        "not " if callsMadeThisMonth >= numberOfCallsAllowedByToday else ""
    )
    flightQueryString = (
        f"Query {logStringModifier}"
        f"allowed! (callsMadeThisMonth={callsMadeThisMonth} is {logStringModifier}less than "
        f"numberOfCallsAllowedByToday={numberOfCallsAllowedByToday})"
    )
    logging.info(flightQueryString)
    return callsMadeThisMonth >= numberOfCallsAllowedByToday


def makeFlightAwareUrlRequest(url, payload):
    try:
        response = requests.get(
            apiUrl + url,
            params=payload,
            headers=auth_header,
            timeout=5,
        )

        response.raise_for_status()  # throws error on http failure code
        return response
    except requests.exceptions.HTTPError as error:
        logging.error(f"Error executing request error={error}")
        return None


def requestFlightData():

    if testMode:
        with open("test/test-flights-data.json") as file:
            return json.load(file)

    if flightQueryIsNotAllowed():
        raise QueryQuotaExceededException()

    bottomLeftLon, bottomLeftLat, topRightLon, topRightLat = getZoneParameters()

    logging.info(
        f"zone parameters in use: bottomLeftLon={bottomLeftLon}, "
        f"bottomLeftLat={bottomLeftLat}, topRightLon={topRightLon}, "
        f"topRightLat={topRightLat}"
    )

    return json.loads(
        makeFlightAwareUrlRequest(
            f"flights/search?query=-latlong%20%22{bottomLeftLat}%20{bottomLeftLon}%20{topRightLat}%20{topRightLon}%22",
            {"max_pages": 2},
        )._content.decode("utf-8")
    )["flights"]


def extractData(flights):
    if not flights:
        logging.info("No flights overhead")
        return []

    flightDataList = []
    logging.info(f"flights={flights}")

    for flight in flights:

        flightData = {}

        # validate all the data is present
        if (
            not flight
            or "origin" not in flight
            or "destination" not in flight
            or "last_position" not in flight
            or "ident_iata" not in flight
        ):
            continue
        originData = flight["origin"]

        if not originData or "name" not in originData or "code_iata" not in originData:
            continue

        destinationData = flight["destination"]
        if (
            not destinationData
            or "name" not in destinationData
            or "code_iata" not in destinationData
        ):
            continue

        lastPositionData = flight["last_position"]
        if not lastPositionData or "heading" not in lastPositionData:
            continue

        # extract data
        flightData["flightOriginName"] = originData["name"]
        flightData["flightOriginCode"] = originData["code_iata"]
        flightData["flightDestinationName"] = destinationData["name"]
        flightData["flightDestinationCode"] = destinationData["code_iata"]
        flightData["heading"] = lastPositionData["heading"]
        flightData["flightNumber"] = flight["ident_iata"]

        flightDataList.append(flightData)

    return flightDataList


def printFlightData(flights):

    for flight in flights:
        logging.info(f"Flight: {flight['flightNumber']}")
        logging.info(
            f"\tOrigin: {flight['flightOriginCode']} ({flight['flightOriginName']})"
        )
        logging.info(
            f"\tDestination: {flight['flightDestinationCode']} ({flight['flightDestinationName']})"
        )
        logging.info(f"\tFlight heading: {flight['heading']} degrees")

        if len(flights) > 1:
            logging.info("")


if __name__ == "__main__":
    pass
    # main()
    # flightQueryIsAllowed()
