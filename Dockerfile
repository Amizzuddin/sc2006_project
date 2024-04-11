ARG REPOSITORY_NAME

############################################### BASE IMAGE ###############################################
FROM ubuntu:22.04 as base

ARG REPOSITORY_NAME
WORKDIR /root/$REPOSITORY_NAME

ARG DEBIAN_FRONTEND=noninteractive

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
WORKDIR /root/$REPOSITORY_NAME

COPY . .

# ENV FLASK_APP=WORKDIR/main.py
EXPOSE 5000

ENTRYPOINT python3 main.py
# CMD flask run --host 0.0.0.0
