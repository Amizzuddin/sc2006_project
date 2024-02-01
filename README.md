# sc2006_project
Software Engineering

- [sc2006\_project](#sc2006_project)
  - [Getting Started](#getting-started)
    - [Prerequisites](#prerequisites)
    - [Getting things running](#getting-things-running)

## Getting Started

### Prerequisites
Making assumption that you will be working on Windows OS, You will require to download the following tools to get started
1. [Visual Studio Code](https://code.visualstudio.com/download): IDE that supports devcontainer
2. [Docker]([doc](https://www.docker.com/products/docker-desktop/)): Development will be done in devcontainer, The reason for this approach so all of us will be using the same tools. In addition, I did not upload the docker image on docker hub registry because I want to keep the image as private. In other words you are required to build the image on your local machine
3. [WSL2](https://learn.microsoft.com/en-us/windows/wsl/install): For convenience, I strongly recommend that you have WSL2 installed on your windows machine as I am running the same setup as well. This way I can support if you have difficulties in getting things setup. More importantly, this will reduce the headache to setup MS SQL database, GIT related actions and etc.

**NOTE**: If you are working on Linux or MAC, you will not need WSL2 setup

### Getting things running
Once you have the step [above](#prerequisites), you will need to do the following:

1. [Setup Github SSH keys](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/generating-a-new-ssh-key-and-adding-it-to-the-ssh-agent): This will ne needed for easier git actions such as commit, push and PR
2. Run/Launch both docker your machine. You dont have to do anything else, Just make sure docker is running cause this step is required to run docker containers on WSL2
3. Start WSL2, this should  take you to `/home` directory of the Ubuntu terminal (WSL2 only support Ubuntu distros)
4. Clone this repository but the following command 
    ```
    git clone git@github.com:Amizzuddin/sc2006_project.git
    ```
    This should create a folder named `sc2006_project` on your `/home` directory
5. Now change your directory to the root of the repository by using the following command:
   ```
   cd ~/sc2006_project
   ```
7. Ensure you are at the right directory, you can execute the following command:
   ```
   pwd
   ```
   you should have something like `/home/<username>/sc2006_project` unless you place the repository some other directory this will be different from the provided example
8. Next, buil the image, Run the following command:
   ```
   bash build_image.sh
   ```
9. Once build image is successful, when you run the following command:
   ```
   docker images 
   ```
   you should have the following printout:
   ```
   REPOSITORY                       TAG           IMAGE ID       CREATED        SIZE
    sc2006_project                   latest        2fc2cb0d7727   2 days ago     2.45GB
    mcr.microsoft.com/mssql/server   2022-latest   ffdd6981a89e   2 months ago   1.58GB
   ```
   REMARKS: If you have issue and not sure how to go about, DO NOT HESITATE to contact me. Please do it over teams cause I can at least see your screen
10. Run VSCode by the following command:
   ```
   code .
   ```
11. Now proceed to run the VScode in devcontainer mode. Refer the below image for more guide:
   ![Devcontainer Guide](/media/DevcontainerGuide.gif)
12. You should be good for develoment now

