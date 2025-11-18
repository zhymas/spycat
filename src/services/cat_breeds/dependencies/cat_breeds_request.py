from src.services.cat_breeds.cat_breeds_request import CatBreedsRequest
from src.services.request.request_service import RequestService

def cat_breeds_request() -> CatBreedsRequest:
    request_service = RequestService()
    return CatBreedsRequest(request_service)