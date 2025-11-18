from typing import List

from src.apps.missions.interfaces.mission_repository_interface import MissionRepositoryInterface
from src.apps.missions.models import Mission


class MissionRepository(MissionRepositoryInterface):
    def get_all_missions(self) -> List[Mission]:
        return Mission.objects.all()

    def get_mission_by_id(self, mission_id: int) -> Mission:
        return Mission.objects.get(id=mission_id)
    
    def create_mission(self, mission: dict) -> Mission:
        return Mission.objects.create(**mission)

    def update_mission(self, mission_id: int, mission: dict) -> int:
        return Mission.objects.filter(id=mission_id).update(**mission)

    def delete_mission(self, mission_id: int) -> None:
        mission = self.get_mission_by_id(mission_id)
        if mission:
            mission.delete()
            return None
        raise ValueError(f"Mission with id {mission_id} not found")
    