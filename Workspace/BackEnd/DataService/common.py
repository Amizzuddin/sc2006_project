import traceback
import requests
from requests.exceptions import HTTPError, Timeout
from typing import Optional, Any

# adding lines 7 to 12 so that able to import files from parent folder
import sys
from os.path import dirname, realpath, join

file_dir = dirname(realpath(__file__))
file_dir = join(file_dir, "../../..")
sys.path.insert(0, file_dir)

from Workspace.logger import logger


def get_api_data(api_url: str) -> Optional[dict[str, Any]]:
    try:
        response = requests.get(api_url)
        if response.status_code != 200:
            raise HTTPError(response)

        logger.debug(type(response))
        return response.json()

    except Exception as ex:
        logger.error(f"{type(ex)}:\n{traceback.format_exc()}")
