ARG REPOSITORY_NAME
ARG ROOT_DIRECTORY=/root

############################################### BASE IMAGE ###############################################
FROM ubuntu:22.04 as base

# ARG DEBIAN_FRONTEND=noninteractive

SHELL ["/bin/bash", "-c"]

# Using RUN cache to speed up and prevent fetch all of your packages from the internet each time
RUN --mount=target=/var/lib/apt/lists,type=cache,id=apt \
    --mount=target=/var/`cache/apt,type=cache,id=apt \
    apt-get update && apt-get upgrade -y

# Common packages required by application
RUN --mount=target=/var/lib/apt/lists,type=cache,id=apt \
    --mount=target=/var/cache/apt,type=cache,id=apt \
    apt-get install -y --no-install-recommends \
    python3-dev \
    python3-pip

# install python packages required by application
COPY requirements.txt .
RUN --mount=type=cache,id=pip,target=/root/.cache \
    python3 -m pip install --upgrade -r requirements.txt

############################################### DEVELOPMENT IMAGE ###############################################
FROM base AS DEV

# ARG REPOSITORY_NAME
# ARG ROOT_DIRECTORY=/root
# ARG WORKSPACE=${ROOT_DIRECTORY}/${REPOSITORY_NAME}

# Github related
RUN --mount=target=/var/lib/apt/lists,type=cache,id=apt \
    --mount=target=/var/cache/apt,type=cache,id=apt \
    apt-get update && apt-get install -y --no-install-recommends \
    git \
    ssh

# SC2006 Development related (including extension)
# RUN --mount=target=/var/lib/apt/lists,type=cache,id=apt \
#     --mount=target=/var/cache/apt,type=cache,id=apt \
#     apt-get install -y --no-install-recommends 

# Set this for docker devcontainer mounting source code folder from host
# otherwise there is warning dubious ownership
RUN git config --global --add safe.directory "*"

############################################### PRODUCTION IMAGE ###############################################
FROM base as PROD

ARG REPOSITORY_NAME
ARG ROOT_DIRECTORY=/root
ARG WORKSPACE=${ROOT_DIRECTORY}/${REPOSITORY_NAME}