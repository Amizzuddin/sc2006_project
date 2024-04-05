#!/bin/bash

BUILD_COMMAND=${1:-"docker"}
IMAGE_TYPE=${2:-"dev"}

get_repository_name(){
    REPOSITORY_NAME=$(basename -s .git `git config --get remote.origin.url`)
    echo $REPOSITORY_NAME # Print the 'return value' to stdout
}

IMAGE_NAME=$(get_repository_name)

get_build_args(){
    
    BUILD_ARGS=""
    if [[ $IMAGE_TYPE == "dev" ]];
    then
        BUILD_ARGS="--build-arg REPOSITORY_NAME=$IMAGE_NAME -f Dockerfile -t ${IMAGE_NAME}_dev:latest --target DEV ."
    elif [[ $IMAGE_TYPE == "prod" ]];
    then
        BUILD_ARGS="--build-arg REPOSITORY_NAME=$IMAGE_NAME -f Dockerfile -t $IMAGE_NAME:latest --target PROD ."
    else
        echo "UNKNOWN IMAGE TYPE, Exit program!"
        exit 1
    fi
    echo $BUILD_ARGS # Print the 'return value' to stdout
}

BUILD_ARGS=$(get_build_args)

build_image(){

    echo "Building $IMAGE_NAME $IMAGE_TYPE $BUILD_COMMAND image!"

    if [[ $BUILD_COMMAND == "podman" ]];
    then
        podman build --network host --format docker $BUILD_ARGS
    elif [[ $BUILD_COMMAND == "docker" ]];
    then
        docker build --network host $BUILD_ARGS
    else
        echo "UNKNOWN BUILD COMMAND, Exit program!"
        exit 1
    fi
}

print_help() {
    echo -e "\nUsage:"
    echo -e "  $1 [command] [target]\n"
    echo "Available commands:"
    echo -e "  build    Build container image"
    echo -e "  pull     Pull from registry ($REGISTRY)"
    echo -e "  push     Push to registry ($REGISTRY)"
    echo -e "  test     Test container image"
    echo -e "  tag      Return image tag"
    echo "Available targets:"
    echo -e "  dev   Devcontainer image (${PROD_IMG})"
    exit
}

build_image