#!/bin/bash

BUILD_COMMAND=${1:-"docker"}

get_repository_name(){
    REPOSITORY_NAME=$(basename -s .git `git config --get remote.origin.url`)
    echo $REPOSITORY_NAME # Print the 'return value' to stdout
}

IMAGE_NAME=$(get_repository_name)

build_image(){

    echo "Building $IMAGE_NAME $BUILD_COMMAND image!"

    if [[ $BUILD_COMMAND == "podman" ]];
    then
        podman build --network host --format docker \
            --build-arg REPOSITORY_NAME=$IMAGE_NAME \
            -f Dockerfile -t $IMAGE_NAME:latest .
    elif [[ $BUILD_COMMAND == "docker" ]];
    then
        docker build --network host \
            --build-arg REPOSITORY_NAME=$IMAGE_NAME \
            -f Dockerfile -t $IMAGE_NAME:latest .
    else
        echo "UNKNOWN BUILD COMMAND, Exit program!"
        exit 1
    fi
}

build_image