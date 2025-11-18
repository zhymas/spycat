from abc import ABC, abstractmethod
from typing import List
from src.apps.missions.models import Mission


class MissionRepositoryInterface(ABC):
    @abstractmethod
    def get_all_missions(self) -> List[Mission]:
        pass

    @abstractmethod
    def get_mission_by_id(self, mission_id: int) -> Mission:
        pass

    @abstractmethod
    def create_mission(self, mission: dict) -> Mission:
        pass

    @abstractmethod
    def update_mission(self, mission_id: int, mission: dict) -> int:
        pass

    @abstractmethod
    def delete_mission(self, mission_id: int) -> None:
        pass