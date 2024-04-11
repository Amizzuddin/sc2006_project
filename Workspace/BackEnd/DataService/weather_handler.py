"""
@File    :   ~/sc2006_project/Workspace/BackEnd/DataService/weather_handler.py
@Time    :   2024/04/07 21:55:54
@Author  :   Amizzuddin Amin Chan
@Desc    :   Handles Weather data with the following actions:
            1) Retrieving data from source (API)
            2) Convert into common dataclass
            3) Provide interface method to request for weather information
"""

from datetime import datetime
from typing import Any, Optional

from dacite import Config, from_dict

from Workspace.BackEnd.DataService.common import get_api_data
from Workspace.BackEnd.DataService.data_type import (
    locationWeatherInfo,
    weatherInfoResponse,
)
from Workspace.data_type import locationType, weatherLocationType
from Workspace.logger import logger


class WeatherHandler:
    def __init__(self) -> None:
        # 24 hour data
        # self.prefix_weather_url: str = "https://api.data.gov.sg/v1/environment/24-hour-weather-forecast?date="
        # 2 hour data
        self.prefix_weather_url: str = (
            "https://api.data.gov.sg/v1/environment/2-hour-weather-forecast"
        )

    def get_weather_info(self, location: locationType) -> locationWeatherInfo:
        logger.debug(location)

        weather_data_from_source = self.__get_weather_data_from_source()

        weather_info = self.__extract_weather_info_by_location_type(
            response_weather_info=weather_data_from_source, location=location
        )
        if weather_info is None:
            raise RuntimeError(f"Unable to retrieve weather info for {location}")

        return weather_info

    def __get_weather_data_from_source(self) -> weatherInfoResponse:
        logger.debug(self.prefix_weather_url)

        response_date = get_api_data(api_url=self.prefix_weather_url)
        logger.debug(response_date)

        if response_date is None:
            raise RuntimeError("Invalid response data of type 'None'")

        translated_data = self.__translate_response_data(response_data=response_date)
        logger.debug(translated_data)
        return translated_data

    # NOTE: Only Extract first item of weatherInfoResponse.items
    def __extract_weather_info_by_location_type(
        self, response_weather_info: weatherInfoResponse, location: locationType
    ) -> Optional[locationWeatherInfo]:
        translated_weather_location_type = weatherLocationType.location_type_mapping(
            location
        )

        for weather_info in response_weather_info.items:
            for location_weather_forcast in weather_info.forecasts:
                if location_weather_forcast.area is translated_weather_location_type:
                    return location_weather_forcast

        return None

    def __translate_response_data(
        self, response_data: dict[str, Any]
    ) -> weatherInfoResponse:
        return from_dict(
            data_class=weatherInfoResponse,
            data=response_data,
            config=Config(
                cast=[float, str],
                type_hooks={
                    datetime: lambda timestamp: datetime.fromisoformat(timestamp),
                    weatherLocationType: lambda _location_type: weatherLocationType(
                        str(_location_type).upper()
                    ),
                },
            ),
        )
