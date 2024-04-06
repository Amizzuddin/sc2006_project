ARG REPOSITORY_NAME
# ARG ROOT_DIRECTORY=/root

############################################### BASE IMAGE ###############################################
FROM ubuntu:22.04 as base

ARG REPOSITORY_NAME
WORKDIR /root/$REPOSITORY_NAME

ARG DEBIAN_FRONTEND=noninteractive

SHELL ["/bin/bash", "-c"]
# ENV PUPPETEER_EXECUTABLE_PATH=/usr/bin/chromium-browser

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

# Common packages required by application
RUN --mount=target=/var/lib/apt/lists,type=cache,id=apt \
    --mount=target=/var/cache/apt,type=cache,id=apt \
    apt-get install -y \
    wget \
    gpg \
    python-landslide

RUN wget -q -O - https://dl.google.com/linux/linux_signing_key.pub | gpg --dearmour -o /usr/share/keyrings/chrome-keyring.gpg

RUN sh -c 'echo "deb [arch=amd64 signed-by=/usr/share/keyrings/chrome-keyring.gpg] http://dl.google.com/linux/chrome/deb/ stable main" > /etc/apt/sources.list.d/google.list'

RUN --mount=target=/var/lib/apt/lists,type=cache,id=apt \
    --mount=target=/var/cache/apt,type=cache,id=apt \
    apt-get update && apt-get install -y --no-install-recommends \
    google-chrome-stable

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
RUN --mount=target=/var/lib/apt/lists,type=cache,id=apt \
    --mount=target=/var/cache/apt,type=cache,id=apt \
    apt-get install -y --no-install-recommends \
    default-jre \
    default-jdk \
    curl

# # Docker packages required by application
# RUN --mount=target=/var/lib/apt/lists,type=cache,id=apt \
#     --mount=target=/var/cache/apt,type=cache,id=apt \
#     apt-get install -y --no-install-recommends \
#     apt-transport-https \
#     ca-certificates \
#     software-properties-common

# RUN curl -fsSL https://download.docker.com/linux/ubuntu/gpg | gpg --dearmor -o /usr/share/keyrings/docker-archive-keyring.gpg

# RUN echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/docker-archive-keyring.gpg] https://download.docker.com/linux/ubuntu $(lsb_release -cs) stable" | tee /etc/apt/sources.list.d/docker.list > /dev/null

# RUN --mount=target=/var/lib/apt/lists,type=cache,id=apt \
#     --mount=target=/var/cache/apt,type=cache,id=apt \
#     apt-get update && apt-get install -y --no-install-recommends \
#     docker-ce \
#     docker-ce-cli \
#     containerd.io \
#     docker-buildx-plugin \
#     docker-compose-plugin

# Import Yarn GPG key
RUN curl -sL https://dl.yarnpkg.com/debian/pubkey.gpg | gpg --dearmor -o /usr/share/keyrings/yarn.gpg

# Configure Yarn repository
RUN echo "deb [signed-by=/usr/share/keyrings/yarn.gpg] https://dl.yarnpkg.com/debian/ stable main" | tee /etc/apt/sources.list.d/yarn.list

# Update APT and install Yarn
RUN apt-get update && apt-get install -y --no-install-recommends yarn

# install python packages required for development
COPY .devcontainer/requirements.txt devcontainer_requirements.txt
RUN --mount=type=cache,id=pip,target=/root/.cache \
    python3 -m pip install --upgrade -r devcontainer_requirements.txt

# Set this for docker devcontainer mounting source code folder from host
# otherwise there is warning dubious ownership
RUN git config --global --add safe.directory "*"

############################################### PRODUCTION IMAGE ###############################################
FROM base as PROD

ARG REPOSITORY_NAME
ARG ROOT_DIRECTORY=/root
ARG WORKSPACE=${ROOT_DIRECTORY}/${REPOSITORY_NAME}
