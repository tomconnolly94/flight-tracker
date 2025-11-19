import logging
import geocoder


def getZoneParameters():

    # defaults
    currentLatitude = 51.476439
    currentLongitude = -0.119176

    locationRadius = 0.1
    try:
        latLngData = geocoder.ip("me").latlng
        currentLatitude = latLngData[0]
        currentLongitude = latLngData[1]
    except Exception as exception:
        logging.error(exception)

    logging.info(f"Location determined as lat={currentLatitude} lon={currentLongitude}")

    bottomLeftLon = currentLongitude - locationRadius
    bottomLeftLat = currentLatitude - locationRadius
    topRightLon = currentLongitude + locationRadius
    topRightLat = currentLatitude + locationRadius
    return bottomLeftLon, bottomLeftLat, topRightLon, topRightLat
