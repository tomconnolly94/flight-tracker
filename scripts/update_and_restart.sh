#!/bin/sh

SCRIPTDIR=$(dirname "$0")
CONTAINER_NAME=flight-tracker

cd $SCRIPTDIR/..
git pull

# stop the containers
docker stop $CONTAINER_NAME

# remove the previous container
docker rm $CONTAINER_NAME

# rebuild docker image
# docker build --no-cache -t tx-analyser .
docker build -t $CONTAINER_NAME .

# exit if docker build fails
if [ $? -ne 0 ] ; then
    exit 1
fi

docker run --restart unless-stopped --name $CONTAINER_NAME -d $CONTAINER_NAME:latest
# docker run --mount source=txanalyser-logs-volume,target=/var/log/txanalyser/ -p 8082:8082 --name tx-analyser -d tx-analyser:latest

# exit if docker run fails
if [ $? -ne 0 ] ; then
    exit 2
fi

cd -
