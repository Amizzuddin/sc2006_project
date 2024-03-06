from dataclasses import dataclass, field
from dataclasses_json import dataclass_json
from yamldataclassconfig import YamlDataClassConfig

# adding lines 6 to 9 so that able to import files from parent folder
import sys
from os.path import dirname, realpath, join, isfile

current_file_dir = dirname(realpath(__file__))
file_dir = join(current_file_dir, "../../..")
sys.path.insert(0, file_dir)

from Workspace.BackEnd.DataService.data_type import datasetManifest


@dataclass_json
@dataclass
class manifestConfig(YamlDataClassConfig):
    manifest: list[datasetManifest] = field(default_factory=lambda: [])

    # def __str__(self) -> str:
    #     return f"manifest: {str(self.manifest)}"
