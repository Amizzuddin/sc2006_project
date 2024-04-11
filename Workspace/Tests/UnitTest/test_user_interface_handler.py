#!/usr/bin/env python3
"""
@File    :   ~/sc2006_project/Workspace/Tests/UnitTest/test_user_interface_handler.py
@Time    :   2024/04/10 21:48:55
@Author  :   Amizzuddin Amin Chan
@Desc    :   Unit Test to User Interface Page. Ensure Flask App is working
"""

from flask.testing import FlaskClient


def test_home_page(mock_user_interface_client: FlaskClient) -> None:
    result = mock_user_interface_client.get("/")
    assert result.status_code == 200


def test_browse_page(mock_user_interface_client: FlaskClient) -> None:
    get_result = mock_user_interface_client.get("/browse")
    assert get_result.status_code == 200

    post_result = mock_user_interface_client.post(
        "/browse",
        data={
            "flat_type": "1 ROOM",
            "town": "ANG MO KIO",
            "storey_range": "1",
            "remaining_lease": "1",
            "floor_area_sqm": "31",
        },
    )
    assert post_result.status_code == 200
