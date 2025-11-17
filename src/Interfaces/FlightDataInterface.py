import requests
import os
import logging
import geocoder

apiKey = os.getenv("FLIGHTAWARE_API_KEY")
apiUrl = "https://aeroapi.flightaware.com/aeroapi/"

payload = {"max_pages": 2}
auth_header = {"x-apikey": apiKey}


def getZoneParameters():

    # defaults
    currentLatitude = 51.476439
    currentLongitude = -0.119176

    locationRadius = 0.04
    latLngData = geocoder.ip("me").latlng
    currentLatitude = latLngData[0]
    currentLongitude = latLngData[1]

    bottomLeftLon = currentLongitude - locationRadius
    bottomLeftLat = currentLatitude - locationRadius
    topRightLon = currentLongitude + locationRadius
    topRightLat = currentLatitude + locationRadius
    return bottomLeftLon, bottomLeftLat, topRightLon, topRightLat


def requestFlightData():
    bottomLeftLon, bottomLeftLat, topRightLon, topRightLat = getZoneParameters()

    logging.info(
        f"zone parameters in use: bottomLeftLon={bottomLeftLon}, bottomLeftLat={bottomLeftLat}, topRightLon={topRightLon}, topRightLat={topRightLat}"
    )
    try:
        response = requests.get(
            apiUrl
            + f"flights/search?query=-latlong%20%22{bottomLeftLat}%20{bottomLeftLon}%20{topRightLat}%20{topRightLon}%22",
            params=payload,
            headers=auth_header,
            timeout=5,
        )

        response.raise_for_status()  # throws error on http failure code
    except requests.exceptions.HTTPError as error:
        logging.error(f"Error executing request error={error}")


def extractData(flights):
    if not flights:
        logging.info("No flights overhead")
        return []

    flightDataList = []

    for flight in flights:

        flightData = {}
        print(flight)

        # extract data
        flightData["flightOriginName"] = flight["origin"]["name"]
        flightData["flightOriginCode"] = flight["origin"]["code_iata"]
        flightData["flightDestinationName"] = flight["destination"]["name"]
        flightData["flightDestinationCode"] = flight["destination"]["code_iata"]
        flightData["heading"] = flight["last_position"]["heading"]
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


# Defining main function
def main():
    printFlightData(extractData(requestFlightData()))


if __name__ == "__main__":
    main()
