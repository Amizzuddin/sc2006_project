from re import findall
from typing import Union
import sys
from os.path import dirname, realpath, join

file_dir = dirname(realpath(__file__))
file_dir = join(file_dir, "../../..")
sys.path.insert(0, file_dir)
from Workspace.logger import logger
from Workspace.data_type import storeyRange, remainingLease, locationTypeCode, locationType, flatTypeCode, flatType


def get_int_from_str(data: str) -> list[int]:

    return_list: list[int] = list()

    if not isinstance(data, str):
        logger.error(f"Invalid type: {type(data)}")
        return return_list

    return [int(number_string) for number_string in findall(r"\b\d+\b", data)]


# not required
def storey_range_conversion(storey_range: Union[str, int]) -> storeyRange:

    if isinstance(storey_range, str):
        storey_range_int = get_int_from_str(storey_range)
        if len(storey_range_int) != 2:
            logger.error(f"Invalid storey_range: {storey_range_int}")
            return 0
        return int(sum(storey_range_int) / 6) + 1
    else:
        logger.debug("int to str conversion")
        temp = 3 * storey_range
        return f"{temp-2} TO {temp}"


# keep it as years instead
def remaining_lease_conversion(remaining_lease: str) -> remainingLease:
    years_months_int = get_int_from_str(remaining_lease)

    if len(years_months_int) < 1 or len(years_months_int) > 2:
        logger.error(f"Invalid remaining_lease: {years_months_int}")
        return 0
    return years_months_int[0] * 12 + (0 if len(years_months_int) == 1 else years_months_int[1])


def town_conversion(town: Union[locationType, str]) -> locationTypeCode:
    # logger.debug(f"{town}: {type(town)}")

    if isinstance(town, str):
        town = locationType(town)

    # logger.debug(f"{town}: {type(town)}")
    enum_list = list(locationType)
    # logger.debug(enum_list)
    # logger.debug(len(enum_list))
    # logger.debug(enum_list.index(town) + 1)
    return enum_list.index(town) + 1


def flat_type_conversion(flat_type: Union[flatType, str]) -> flatTypeCode:
    # logger.debug(f"{flat_type}: {type(flat_type)}")

    if isinstance(flat_type, str):
        flat_type = flatType(flat_type)

    # logger.debug(f"{flat_type}: {type(flat_type)}")
    enum_list = list(flatType)
    # logger.debug(enum_list)
    # logger.debug(len(enum_list))
    # logger.debug(enum_list.index(flat_type) + 1)

    return enum_list.index(flat_type) + 1
