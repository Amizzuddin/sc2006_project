import traceback
from datetime import datetime
from typing import Any
from dacite import from_dict, Config
from dataclasses import dataclass


import sys
from os import listdir
from os.path import dirname, realpath, join, isfile

current_file_dir = dirname(realpath(__file__))
file_dir = join(current_file_dir, "../../..")
sys.path.insert(0, file_dir)

from Workspace.logger import logger
from Workspace.data_type import weatherInfo, locationType, locationName
from Workspace.BackEnd.DataService.data_type import weatherInfoResponse
from Workspace.BackEnd.DataService.common import get_api_data

if __name__ == "__main__":
    import logging


class WeatherHandler:
    def __init__(self) -> None:
        # self.prefix_weather_url: str = "https://api.data.gov.sg/v1/environment/24-hour-weather-forecast?date=" # 24 hour data
        self.prefix_weather_url: str = "https://api.data.gov.sg/v1/environment/2-hour-weather-forecast"  # 2 hour data

    def get_weather_info(self) -> weatherInfo:
        # today_date = datetime.now()
        # logger.debug(f"{today_date} VS {today_date.date()}")
        # api_url = f"{self.prefix_weather_url}{today_date.date()}"
        # logger.debug(api_url)

        api_url = self.prefix_weather_url
        logger.debug(api_url)

        try:
            response_date = get_api_data(api_url=api_url)
            logger.debug(response_date)
            translated_data = self.__translate_response_data(response_data=response_date)
            logger.debug(translated_data)
            return translated_data

        except Exception as ex:
            logger.error(f"{type(ex)}:\n{traceback.format_exc()}")

    def __translate_response_data(self, response_data: dict[str, Any]) -> weatherInfo:
        return from_dict(
            data_class=weatherInfoResponse,
            data=response_data,
            config=Config(
                cast=[float, str],
                type_hooks={
                    datetime: lambda timestamp: datetime.fromisoformat(timestamp),
                    weatherInfo: lambda _weather_info: weatherInfo(**_weather_info),
                    locationName: lambda _location_type: locationName(str(_location_type).upper()),
                },
            ),
        )


if __name__ == "__main__":
    logger.setLevel(logging.DEBUG)
    logger.info("Starting Dataset Handler Unit Test")

    weatherHandler = WeatherHandler()
    weatherHandler.get_weather_info()
