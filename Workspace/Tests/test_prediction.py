#!/usr/bin/env python3

from os import getcwd

from Workspace.common import logger

# from pytest import LogCaptureFixture, fixture


# @fixture
# def mock_dataframe():
#     pass


# def test_train(cap_log: LogCaptureFixture) -> None:
def test_train() -> None:
    logger.debug(getcwd())
    # logger.debug("test")
    # assert f"Fail to predict" in cap_log.text
