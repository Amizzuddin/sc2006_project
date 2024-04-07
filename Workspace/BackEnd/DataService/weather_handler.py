"""
@File    :   ~/sc2006_project/Workspace/BackEnd/DataService/weather_handler.py
@Time    :   2024/04/07 21:55:54
@Author  :   Amizzuddin Amin Chan
@Desc    :   Handles Weather data with the following actions:
            1) Retrieving data from source (API)
            2) Convert into common dataclass
            3) Provide interface method to request for weather information
"""

import traceback
from datetime import datetime
from typing import Any, Optional

from dacite import Config, from_dict

from Workspace.BackEnd.data_type import locationName
from Workspace.BackEnd.DataService.common import get_api_data
from Workspace.BackEnd.DataService.data_type import weatherInfo, weatherInfoResponse
from Workspace.logger import logger

# from dataclasses import dataclass
# from Workspace.data_type import weatherInfo, locationType, locationName
# import sys
# from os import listdir
# from os.path import dirname, realpath, join, isfile


class WeatherHandler:
    def __init__(self) -> None:
        # 24 hour data
        # self.prefix_weather_url: str = "https://api.data.gov.sg/v1/environment/24-hour-weather-forecast?date="
        # 2 hour data
        self.prefix_weather_url: str = (
            "https://api.data.gov.sg/v1/environment/2-hour-weather-forecast"
        )

    def get_weather_info(self) -> weatherInfo:
        # today_date = datetime.now()
        # logger.debug(f"{today_date} VS {today_date.date()}")
        # api_url = f"{self.prefix_weather_url}{today_date.date()}"
        # logger.debug(api_url)

        api_url = self.prefix_weather_url
        logger.debug(api_url)

        response_date: Optional[dict[str, Any]] = None
        try:
            response_date = get_api_data(api_url=api_url)
            logger.debug(response_date)

        except Exception as ex:
            logger.error(f"{type(ex)}:\n{traceback.format_exc()}")

        if response_date is None:
            raise RuntimeError("Invalid response data of type 'None'")

        translated_data = self.__translate_response_data(response_data=response_date)
        logger.debug(translated_data)
        return translated_data

    def __translate_response_data(self, response_data: dict[str, Any]) -> weatherInfo:
        return from_dict(
            data_class=weatherInfoResponse,
            data=response_data,
            config=Config(
                cast=[float, str],
                type_hooks={
                    datetime: lambda timestamp: datetime.fromisoformat(timestamp),
                    weatherInfo: lambda _weather_info: weatherInfo(**_weather_info),
                    locationName: lambda _location_type: locationName(
                        str(_location_type).upper()
                    ),
                },
            ),
        )


# if __name__ == "__main__":
#     logger.setLevel(logging.DEBUG)
#     logger.info("Starting Dataset Handler Unit Test")

#     weatherHandler = WeatherHandler()
#     weatherHandler.get_weather_info()
