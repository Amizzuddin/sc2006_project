ARG REPOSITORY_NAME
ARG ROOT_DIRECTORY=/root

############################################### BASE IMAGE ###############################################
FROM ubuntu:22.04 as base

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
    # npm

# Common packages required by application
# RUN --mount=target=/var/lib/apt/lists,type=cache,id=apt \
#     --mount=target=/var/cache/apt,type=cache,id=apt \
#     apt-get install -y \
#     chromium-browser \
#     chromium-browser-* 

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

# Install latest chrome dev package and fonts to support major charsets (Chinese, Japanese, Arabic, Hebrew, Thai and a few others)
# Note: this installs the necessary libs to make the bundled version of Chromium that Puppeteer
# installs, work.
# RUN apt-get update \
#     && apt-get install -y wget gnupg \
#     && wget -q -O - https://dl-ssl.google.com/linux/linux_signing_key.pub | apt-key add - \
#     && sh -c 'echo "deb [arch=amd64] http://dl.google.com/linux/chrome/deb/ stable main" >> /etc/apt/sources.list.d/google.list' \
#     && apt-get update \
#     && apt-get install -y google-chrome-stable fonts-ipafont-gothic fonts-wqy-zenhei fonts-thai-tlwg fonts-kacst fonts-freefont-ttf libxss1 \
#       --no-install-recommends \
#     && rm -rf /var/lib/apt/lists/*

# Install puppeteer so it's available in the container.
# RUN npm init -y &&  \
#     npm i puppeteer \
#     # Add user so we don't need --no-sandbox.
#     # same layer as npm install to keep re-chowned files from using up several hundred MBs more space
#     && groupadd -r pptruser && useradd -r -g pptruser -G audio,video pptruser \
#     && mkdir -p /home/pptruser/Downloads \
#     && chown -R pptruser:pptruser /home/pptruser \
#     && chown -R pptruser:pptruser /node_modules \
#     && chown -R pptruser:pptruser /package.json \
#     && chown -R pptruser:pptruser /package-lock.json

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