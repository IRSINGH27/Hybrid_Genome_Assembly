import sys
sys.path.insert(0,"../Scripts")
from Tools import _folderCreation
import FilePath
import pandas as pd

class Muscle(FilePath.ParentPath):
    def __init__(self) -> None:
        super().__init__()
        