from Workspace.logger import logger, LoggerColor
import trio
import time

async def frontend_app() -> None:
    while True:
        logger.debug(f"{LoggerColor.RED.value}User making frontend request{LoggerColor.RESET.value}")
        backend_prediction()
        await trio.sleep(1.0)

def backend_prediction() -> None:
    logger.debug("Prediction process in progress")
    time.sleep(2.0)
    logger.debug(f"{LoggerColor.GREEN.value}prediction completed! return result{LoggerColor.RESET.value}")

async def backend_api() -> None:
    logger.debug("Backend retrieve data from data.gov.sg")
    await trio.sleep(2.0)
    logger.debug(f"{LoggerColor.RED.value}Backend received new dataset!!!{LoggerColor.RESET.value}")
    backend_train()

def backend_train() -> None:
    logger.debug("Training process in progress")
    time.sleep(2.0)
    logger.debug(f"{LoggerColor.GREEN.value}Training process completed{LoggerColor.RESET.value}")

if __name__ == '__main__':
    logger.info("Run Main application")

    async def execute(duration: float = 10.0) -> None:
        logger.debug("Starting applications")

        timeout_scope = trio.move_on_after(duration)
        with timeout_scope:
            async with trio.open_nursery() as nursery:
                nursery.start_soon(frontend_app)
                nursery.start_soon(backend_api)
            
            if timeout_scope.cancel_called:
                logger.debug("Exceed duration")

        logger.debug("Terminating applications")
    
    trio.run(execute, 10.0)

