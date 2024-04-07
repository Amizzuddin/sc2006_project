"""
@File    :   ~/sc2006_project/Workspace/BackEnd/common.py
@Time    :   2024/04/07 21:35:17
@Author  :   Amizzuddin Amin Chan
@Desc    :   Common methods shared between DataService and AnalysisService
"""

from re import findall
from typing import Union

from Workspace.BackEnd.data_type import (
    flatTypeCode,
    locationType,
    locationTypeCode,
    remainingLease,
    storeyRange,
)
from Workspace.data_type import flatType
from Workspace.logger import logger


def get_int_from_str(data: str) -> list[int]:

    return_list: list[int] = []

    if not isinstance(data, str):
        logger.error(f"Invalid type: {type(data)}")
        return return_list

    return [int(number_string) for number_string in findall(r"\b\d+\b", data)]


# not required
def storey_range_conversion(storey_range: Union[str, int]) -> Union[storeyRange, str]:

    if isinstance(storey_range, str):
        storey_range_int = get_int_from_str(storey_range)
        if len(storey_range_int) != 2:
            logger.error(f"Invalid storey_range: {storey_range_int}")
            return storeyRange(0)
        return storeyRange(int(sum(storey_range_int) / 6) + 1)
    else:
        logger.debug("int to str conversion")
        temp = 3 * storey_range
        return f"{temp-2} TO {temp}"


# keep it as years instead
def remaining_lease_conversion(remaining_lease: str) -> remainingLease:
    years_months_int = get_int_from_str(remaining_lease)

    if len(years_months_int) < 1 or len(years_months_int) > 2:
        logger.error(f"Invalid remaining_lease: {years_months_int}")
        return remainingLease(0)
    return remainingLease(
        years_months_int[0] * 12
        + (0 if len(years_months_int) == 1 else years_months_int[1])
    )


def town_conversion(town: Union[locationType, str]) -> locationTypeCode:
    # logger.debug(f"{town}: {type(town)}")

    if isinstance(town, str):
        town = locationType(town)

    # logger.debug(f"{town}: {type(town)}")
    enum_list = list(locationType)
    # logger.debug(enum_list)
    # logger.debug(len(enum_list))
    # logger.debug(enum_list.index(town) + 1)
    return locationTypeCode(enum_list.index(town) + 1)


def flat_type_conversion(flat_type: Union[flatType, str]) -> flatTypeCode:
    # logger.debug(f"{flat_type}: {type(flat_type)}")

    if isinstance(flat_type, str):
        flat_type = flatType(flat_type)

    # logger.debug(f"{flat_type}: {type(flat_type)}")
    enum_list = list(flatType)
    # logger.debug(enum_list)
    # logger.debug(len(enum_list))
    # logger.debug(enum_list.index(flat_type) + 1)

    return flatTypeCode(enum_list.index(flat_type) + 1)
