from typing import List, Dict, Any

from src.services.cat_breeds.interfaces.cat_breeds_service_interface import CatBreedsServiceInterface
from src.services.cat_breeds.interfaces.cat_breeds_request_interface import CatBreedsRequestInterface
from src.services.cat_breeds.interfaces.cat_breeds_if_exist_interface import CatBreedsIfExistsInterface


class CatBreedsService(CatBreedsServiceInterface):
    def __init__(
        self,
        cat_breeds_request: CatBreedsRequestInterface,
        cat_breeds_if_exist: CatBreedsIfExistsInterface,
    ):
        self.cat_breeds_request = cat_breeds_request
        self.cat_breeds_if_exist = cat_breeds_if_exist

    def get_cat_breeds(self) -> List[Dict[str, Any]]:
        return self.cat_breeds_request.get_cat_breeds()

    def if_exists(self, breed: str, cat_breeds: List[Dict[str, Any]]) -> bool:
        return self.cat_breeds_if_exist.if_exists(breed, cat_breeds)