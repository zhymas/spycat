from abc import ABC, abstractmethod
from typing import List
from src.apps.missions.models import Target


class TargetRepositoryInterface(ABC):
    @abstractmethod
    def get_all_targets(self) -> List[Target]:
        pass

    @abstractmethod
    def get_target_by_id(self, target_id: int) -> Target:
        pass

    @abstractmethod
    def create_target(self, target: dict) -> Target:
        pass

    @abstractmethod
    def update_target(self, target_id: int, target: dict) -> int:
        pass

    @abstractmethod
    def delete_target(self, target_id: int) -> None:
        pass