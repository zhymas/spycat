from typing import List, Dict, Any

from src.services.cat_breeds.interfaces.cat_breeds_if_exist_interface import CatBreedsIfExistsInterface


class CatBreedsIfExists(CatBreedsIfExistsInterface):
    @staticmethod
    def if_exists(breed: str, cat_breeds: List[Dict[str, Any]]) -> bool:
        return any(breed.lower() == cat_breed['name'].lower() for cat_breed in cat_breeds)