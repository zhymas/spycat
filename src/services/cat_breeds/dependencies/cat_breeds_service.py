from src.services.cat_breeds.cat_breeds_service import CatBreedsService
from src.services.cat_breeds.cat_breeds_if_exist import CatBreedsIfExists
from src.services.cat_breeds.dependencies.cat_breeds_request import cat_breeds_request

def cat_breeds_service() -> CatBreedsService:
    breeds_request = cat_breeds_request()
    breeds_if_exist = CatBreedsIfExists()

    return CatBreedsService(
        cat_breeds_request=breeds_request,
        cat_breeds_if_exist=breeds_if_exist,
    )