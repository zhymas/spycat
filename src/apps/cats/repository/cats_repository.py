from typing import List

from src.apps.cats.models import Cat
from src.apps.cats.interfaces.cats_repository_interface import CatsRepositoryInterface


class CatsRepository(CatsRepositoryInterface):
    def get_all_cats(self) -> List[Cat]:
        return Cat.objects.all()

    def get_cat_by_id(self, cat_id: int) -> Cat:
        return Cat.objects.get(id=cat_id)

    def create_cat(self, cat: dict) -> Cat:
        return Cat.objects.create(**cat)

    def update_salary(self, cat_id: int, salary: float) -> int:
        return Cat.objects.filter(id=cat_id).update(salary=salary)

    def delete_cat(self, cat_id: int) -> None:
        cat = self.get_cat_by_id(cat_id)
        if cat:
            cat.delete()
            return None
        raise ValueError(f"Cat with id {cat_id} not found")