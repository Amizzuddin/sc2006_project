#!/bin/bash

echo "Restore all submodules gitdir folder structure in host"
current_folder_name=${PWD##*/}
if [ $current_folder_name == ".devcontainer" ]
then
    cd ..
fi
find . -type f -name ".git" | while read FILE; do sed -i 's@.*git@gitdir: '"$PWD"'\/.git@' $FILE; done

# To address `git insufficient permission for adding an object to repository database .git/objects`
sudo chown -R "${USER:-$(id -un)}" .