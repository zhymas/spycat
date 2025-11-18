from typing import List
from src.apps.missions.interfaces.target_repository_interface import TargetRepositoryInterface
from src.apps.missions.models import Target


class TargetRepository(TargetRepositoryInterface):
    def get_all_targets(self) -> List[Target]:
        return Target.objects.all()

    def get_target_by_id(self, target_id: int) -> Target:
        return Target.objects.get(id=target_id)
    
    def create_target(self, target: dict) -> Target:
        return Target.objects.create(**target)

    def update_target(self, target_id: int, target: dict) -> int:
        return Target.objects.filter(id=target_id).update(**target)

    def delete_target(self, target_id: int) -> None:
        target = self.get_target_by_id(target_id)
        if target:
            target.delete()
            return None
        raise ValueError(f"Target with id {target_id} not found")