from abc import ABC, abstractmethod
from typing import List, Dict, Any


class CatBreedsIfExistsInterface(ABC):
    @abstractmethod
    def if_exists(self, breed: str, cat_breeds: List[Dict[str, Any]]) -> bool:
        pass