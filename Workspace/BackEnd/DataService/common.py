import traceback
from typing import Any, Optional

import requests
from requests.exceptions import HTTPError

from Workspace.logger import logger


def get_api_data(api_url: str) -> Optional[dict[str, Any]]:
    try:
        response = requests.get(api_url)
        if response.status_code != 200:
            raise HTTPError(response)

        # logger.debug(type(response))
        return response.json()

    except Exception as ex:
        logger.error(f"{type(ex)}:\n{traceback.format_exc()}")

    return None
