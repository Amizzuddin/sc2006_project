"""
@File    :   ~/sc2006_project/Workspace/BackEnd/common.py
@Time    :   2024/04/07 21:35:17
@Author  :   Amizzuddin Amin Chan
@Desc    :   Common methods shared between DataService and AnalysisService
"""

from typing import Union

from Workspace.BackEnd.data_type import remainingLease, storeyRange
from Workspace.logger import logger


def storey_range_conversion(storey_range: Union[str, int]) -> Union[storeyRange, str]:
    # example: "storey_range": "01 TO 03",
    if isinstance(storey_range, str):
        return storeyRange(int(storey_range[:2]))
    else:
        logger.debug("int to str conversion")
        temp = 3 * storey_range
        return f"{temp-2} TO {temp}"


def remaining_lease_conversion(remaining_lease: str) -> remainingLease:
    return remainingLease(int(remaining_lease[:2]))
