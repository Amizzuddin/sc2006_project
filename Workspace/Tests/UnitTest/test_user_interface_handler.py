#!/usr/bin/env python3
"""
@File    :   ~/sc2006_project/Workspace/Tests/UnitTest/test_user_interface_handler.py
@Time    :   2024/04/10 21:48:55
@Author  :   Amizzuddin Amin Chan
@Desc    :   Unit Test to User Interface Page. Ensure Flask App is working
"""

from flask.testing import FlaskClient

from Workspace.logger import logger


def test_home_page(mock_user_interface_client: FlaskClient) -> None:
    result = mock_user_interface_client.get("/")
    assert result.status_code == 200


def test_browse_page(mock_user_interface_client: FlaskClient) -> None:
    result = mock_user_interface_client.get("/browse")
    assert result.status_code == 200
    logger.debug(result.get_data())
