"""
@File    :   ~/sc2006_project/Workspace/BackEnd/common.py
@Time    :   2024/04/07 21:35:17
@Author  :   Amizzuddin Amin Chan
@Desc    :   Common methods shared between DataService and AnalysisService
"""

from re import findall
from typing import Union

from Workspace.BackEnd.data_type import remainingLease, storeyRange
from Workspace.logger import logger


def get_int_from_str(data: str) -> list[int]:

    return_list: list[int] = []

    if not isinstance(data, str):
        logger.error(f"Invalid type: {type(data)}")
        return return_list

    return [int(number_string) for number_string in findall(r"\b\d+\b", data)]


# need to replace from from CODE based to taking the first value instead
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
