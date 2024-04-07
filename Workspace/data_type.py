"""
@File    :   ~/sc2006_project/Workspace/data_type.py
@Time    :   2024/04/07 21:34:11
@Author  :   Amizzuddin Amin Chan
@Desc    :   Common Data types shared among FrontEnd and Backend
"""

from dataclasses import dataclass
from enum import Enum
from typing import NewType, Optional

enumMemberCode = NewType("enumMemberCode", int)


class GenericEnumBase(Enum):

    @classmethod
    def from_enum_code(cls, enum_member_index: int) -> "GenericEnumBase":
        # from Workspace.BackEnd.common import logger
        # logger.debug(f"{enum_member_index}, {type(enum_member_index)}")

        if (enum_member_index <= 0) or (enum_member_index > len(cls)):
            raise RuntimeError(
                f"[OUT-OF-RANGE] Invalid enum index: {enum_member_index}."
            )

        index_enum_members = list(cls)
        return index_enum_members[enum_member_index - 1]

    @classmethod
    def response_to_enum_code(
        cls, member_value: Optional[str] = None
    ) -> enumMemberCode:
        # from Workspace.logger import logger
        # logger.debug(f"{cls}, {member_value}")

        for child_class in cls.__subclasses__():
            # logger.debug(f"{child_class} {member_value in child_class._value2member_map_}")
            if member_value in child_class._value2member_map_:
                temp = child_class(member_value)
                return temp.to_enum_code()

        raise RuntimeError(f"Unable to determine Enum type for {member_value}")

    def to_enum_code(self) -> enumMemberCode:
        # from Workspace.logger import logger
        for index, enum_member in enumerate(type(self), start=1):
            # logger.debug(f"[{self}] {index}: {enum_member}")
            if self is enum_member:
                return enumMemberCode(index)

        raise RuntimeError(f"Unable to retrieve code for {self}")


class locationType(GenericEnumBase):
    ANG_MO_KIO: str = "ANG MO KIO"
    BEDOK: str = "BEDOK"
    BISHAN: str = "BISHAN"
    BUKIT_BATOK: str = "BUKIT BATOK"
    BUKIT_MERAH: str = "BUKIT MERAH"
    BUKIT_PANJANG: str = "BUKIT PANJANG"
    BUKIT_TIMAH: str = "BUKIT TIMAH"
    CENTRAL_AREA: str = "CENTRAL AREA"
    CHOA_CHU_KANG: str = "CHOA CHU KANG"
    CLEMENTI: str = "CLEMENTI"
    GEYLANG: str = "GEYLANG"
    HOUGANG: str = "HOUGANG"
    JURONG_EAST: str = "JURONG EAST"
    JURONG_WEST: str = "JURONG WEST"
    KALLANG_WHAMPOA: str = "KALLANG/WHAMPOA"
    MARINE_PARADE: str = "MARINE PARADE"
    PASIR_RIS: str = "PASIR RIS"
    PUNGGOL: str = "PUNGGOL"
    QUEENSTOWN: str = "QUEENSTOWN"
    SEMBAWANG: str = "SEMBAWANG"
    SENGKANG: str = "SENGKANG"
    SERANGOON: str = "SERANGOON"
    TAMPINES: str = "TAMPINES"
    TOA_PAYOH: str = "TOA PAYOH"
    WOODLANDS: str = "WOODLANDS"
    YISHUN: str = "YISHUN"


class flatType(GenericEnumBase):
    ONE_ROOM: str = "1 ROOM"
    TWO_ROOM: str = "2 ROOM"
    THREE_ROOM: str = "3 ROOM"
    FOUR_ROOM: str = "4 ROOM"
    FIVE_ROOM: str = "5 ROOM"
    EXECUTIVE: str = "EXECUTIVE"
    MULTI_GENERATION: str = "MULTI-GENERATION"


@dataclass
class predictPriceParameters:  # UML states as inputParameters
    location_type_code: enumMemberCode
    flat_type_code: enumMemberCode
    storey_range: int
    floor_area_sqm: int
    remaining_lease: int
