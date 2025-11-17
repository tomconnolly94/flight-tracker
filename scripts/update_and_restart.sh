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

docker run --privileged --restart unless-stopped --name $CONTAINER_NAME -d $CONTAINER_NAME:latest

# exit if docker run fails
if [ $? -ne 0 ] ; then
    exit 2
fi

cd -
