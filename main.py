from enum import Enum
from threading import Thread
from typing import cast

from dacite import Config, from_dict

from Workspace.BackEnd.AnalysisService.analysis_handler import AnalysisHandler
from Workspace.BackEnd.DataService.dataset_handler import DatasetHandler
from Workspace.BackEnd.DataService.weather_handler import WeatherHandler
from Workspace.data_type import (
    GenericEnumBase,
    ResponseResult,
    enumMemberCode,
    locationType,
    predictPriceParameters,
)
from Workspace.FrontEnd.user_interface_handler import app, request_queue, response_queue
from Workspace.logger import handler, logger, logging


class MainApplication:
    def __init__(self) -> None:
        self.user_interface = app
        self.user_request_queue = request_queue
        self.response_queue = response_queue
        self.dataset_handler = DatasetHandler()
        self.weather_handler = WeatherHandler()
        self.analysis_handler = AnalysisHandler()

    def setup(self) -> None:
        self.dataset_handler.validate_storage()

    def __translate_request(self, request: dict[str, str]) -> predictPriceParameters:
        return from_dict(
            data_class=predictPriceParameters,
            data=request,
            config=Config(
                cast=[Enum, int],
                type_hooks={
                    enumMemberCode: lambda str_input: GenericEnumBase.response_to_enum_code(
                        member_value=str_input
                    ),
                    int: lambda str_input: int(str_input),
                },
            ),
        )

    def __run_backend(self) -> None:
        while True:
            # Continuously process items from the queue
            request = self.user_request_queue.get()
            # Do something with the item (e.g., print it)
            logger.debug(f"Processing item: {request}")
            translated_request = self.__translate_request(request=request)
            logger.debug(translated_request)

            if not self.dataset_handler.validate_manifest_and_dataset_with_source():
                dataframe = self.dataset_handler.get_dataframe()
                self.analysis_handler.train(dataframe=dataframe)
            predicted_resale_price = self.analysis_handler.predictPrice(
                parameters=translated_request
            )

            location_weather_info = self.weather_handler.get_weather_info(
                location=cast(
                    locationType, locationType.from_enum_code(translated_request.town)
                )
            )
            logger.debug(location_weather_info)

            user_request_response = ResponseResult(
                predicted_resale_price=predicted_resale_price,
                location_weather_info=location_weather_info,
            )

            logger.info(f"Result: {user_request_response}")

            self.response_queue.put(user_request_response)

    def run(self) -> None:
        logger.info("Application running")
        # Start the external function in a separate thread
        self.external_thread = Thread(target=self.__run_backend)
        self.external_thread.daemon = True
        self.external_thread.start()
        self.user_interface.run(host="0.0.0.0")


if __name__ == "__main__":
    handler.setLevel(logging.INFO)
    logger.info("Run Main application")

    main_application = MainApplication()
    main_application.setup()
    main_application.run()
