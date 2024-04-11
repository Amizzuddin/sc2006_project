"""
@File    :   ~/sc2006_project/Workspace/BackEnd/DataService/common.py
@Time    :   2024/04/07 22:06:08
@Author  :   Amizzuddin Amin Chan
@Desc    :   Common methods shared among handlers in DataService
"""

import traceback
from typing import Any, Optional

import requests
from requests.exceptions import HTTPError

from Workspace.BackEnd.DataService.data_type import datasetApiLinks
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


def response_data_api_links_conversion(data: dict[str, str]) -> datasetApiLinks:
    # logger.debug(data)
    return datasetApiLinks(**data)
