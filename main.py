import trio

from Workspace.BackEnd.AnalysisService.analysis_handler import AnalysisHandler
from Workspace.BackEnd.DataService.dataset_handler import DatasetHandler
from Workspace.BackEnd.DataService.weather_handler import WeatherHandler
from Workspace.FrontEnd.user_interface_handler import app, request_queue
from Workspace.logger import logger

# class MainApplication:
#     def __init__(self) -> None:
#         self.user_interface = app
#         self.user_request_queue = request_queue
#         self.dataset_handler = DatasetHandler()
#         self.weather_handler = WeatherHandler()
#         self.analysis_handler = AnalysisHandler()

#     # async def __run_frontend(self) -> None:
#     #     await trio.to_thread.run_sync(lambda: self.user_interface.run(), cancellable=True)

#     # async def __run_backend(self) -> None:
#     #     while True:
#     #         user_request = await trio.to_thread.run_sync(self.user_request_queue.get(), cancellable=True)
#     #         logger.info(f"Execute request: {user_request}")

#     async def async_process(self) -> None:
#         async with trio.open_nursery() as nursery:

#             async def run_frontend() -> None:
#                 await trio.to_thread.run_sync(lambda: self.user_interface.run(), abandon_on_cancel=True)

#             nursery.start_soon(run_frontend)

#             async def run_backend() -> None:
#                 while True:
#                     user_request = await trio.to_thread.run_sync(self.user_request_queue.get(),
# abandon_on_cancel=True)
#                     logger.info(f"Execute request: {user_request}")

#             nursery.start_soon(run_backend)

#             # nursery.start_soon(self.__run_frontend)
#             # nursery.start_soon(self.__run_backend)

#     def run(self) -> None:
#         self.dataset_handler.validate_storage()

#         # self.user_interface.run()
#         logger.info("start running")
#         # trio.run(self.__async_process)


if __name__ == "__main__":
    logger.info("Run Main application")

    # main_application = MainApplication()
    # main_application.run()
    # # main_application.execute()
    # trio.run(main_application.async_process)

    user_interface = app
    user_request_queue = request_queue
    dataset_handler = DatasetHandler()
    weather_handler = WeatherHandler()
    analysis_handler = AnalysisHandler()

    async def async_process() -> None:
        async with trio.open_nursery() as nursery:

            # @async_restart_on_error
            async def run_frontend() -> None:
                await trio.to_thread.run_sync(
                    lambda: user_interface.run(), abandon_on_cancel=True
                )

            nursery.start_soon(run_frontend)

            # @async_restart_on_error
            async def run_backend() -> None:
                while True:
                    user_request = await trio.to_thread.run_sync(
                        user_request_queue.get(), abandon_on_cancel=True
                    )
                    logger.info(f"Execute request: {user_request}")

            nursery.start_soon(run_backend)

            # nursery.start_soon(self.__run_frontend)
            # nursery.start_soon(self.__run_backend)

        # self.dataset_handler.validate_storage()

    logger.info("start running")
    trio.run(async_process)
