from abc import ABC, abstractmethod


class CatBreedsServiceInterface(ABC):
    @abstractmethod
    def get_cat_breeds(self) -> list[str]:
        pass

    @abstractmethod
    def if_exists(self, breed: str) -> bool:
        pass