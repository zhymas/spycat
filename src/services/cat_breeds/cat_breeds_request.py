from typing import List, Dict, Any

from src.services.cat_breeds.interfaces.cat_breeds_request_interface import CatBreedsRequestInterface
from src.services.request.request_service import RequestService
from src.config.settings import CAT_BREEDS_API_URL


class CatBreedsRequest(CatBreedsRequestInterface):
    def __init__(self, request_service: RequestService):
        self.request_service = request_service

    def get_cat_breeds(self) -> List[Dict[str, Any]]:
        return self.request_service.get(url=CAT_BREEDS_API_URL)