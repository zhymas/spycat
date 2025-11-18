from abc import ABC, abstractmethod
from typing import List

from src.apps.cats.models import Cat


class CatsRepositoryInterface(ABC):
    @abstractmethod
    def get_all_cats(self) -> List[Cat]:
        pass

    @abstractmethod
    def get_cat_by_id(self, cat_id: int) -> Cat:
        pass

    @abstractmethod
    def create_cat(self, cat: dict) -> Cat:
        pass

    @abstractmethod
    def update_salary(self, cat_id: int, salary: float) -> int:
        pass

    @abstractmethod
    def delete_cat(self, cat_id: int) -> None:
        pass