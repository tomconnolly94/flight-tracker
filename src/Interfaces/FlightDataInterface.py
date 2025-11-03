import requests
from aeroapi_python.AeroAPI import AeroAPI
import pprint
import os
import logging

apiKey = os.getenv("FLIGHTAWARE_API_KEY")
apiKey = "4YymZ5SvOjgp21xtEuCsGDk6G8jDsoFG"
apiUrl = "https://aeroapi.flightaware.com/aeroapi/"

airport = 'LHR'
payload = {'max_pages': 2}
auth_header = {'x-apikey':apiKey}

bottomLeftLat = "51.465686"
bottomLeftLon = "-0.153234"
topRightLat = "51.526816"
topRightLon = "-0.045176"


def requestFlightData():
    response = requests.get(apiUrl + f"flights/search?query=-latlong%20%22{bottomLeftLat}%20{bottomLeftLon}%20{topRightLat}%20{topRightLon}%22",
        params=payload, headers=auth_header)



    if response.status_code == 200:
        return response.json()["flights"]
    else:
        logging.error("Error executing request")


def extractData(flights):
    if not flights:
        logging.info("No flights overhead")
        return []

    flightDataList = []

    for flight in flights:

        flightData = {}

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
        logging.info(f"\tOrigin: {flight['flightOriginCode']} ({flight['flightOriginName']})")
        logging.info(f"\tDestination: {flight['flightDestinationCode']} ({flight['flightDestinationName']})")
        logging.info(f"\tFlight heading: {flight['heading']} degrees")

        if len(flights) > 1:
            logging.info("")

# Defining main function
def main():
    printFlightData(extractData(requestFlightData()))


if __name__=="__main__":
    main()