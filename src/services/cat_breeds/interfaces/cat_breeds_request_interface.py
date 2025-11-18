from abc import ABC, abstractmethod
from typing import List, Dict, Any


class CatBreedsRequestInterface(ABC):
    @abstractmethod
    def get_cat_breeds(self) -> List[Dict[str, Any]]:
        pass