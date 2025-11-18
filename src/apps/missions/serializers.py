from rest_framework import serializers
from src.apps.missions.models import Mission, Target


class TargetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Target
        fields = ['id', 'name', 'country', 'notes', 'completed', 'mission']
        read_only_fields = ['mission']


class TargetUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Target
        fields = ['notes', 'completed']


class MissionSerializer(serializers.ModelSerializer):
    targets = TargetSerializer(many=True, read_only=True)

    class Meta:
        model = Mission
        fields = ['id', 'cat', 'completed', 'created_at', 'updated_at', 'targets']


class MissionCreateSerializer(serializers.Serializer):
    completed = serializers.BooleanField(default=False)
    targets = TargetSerializer(many=True)

    def validate_targets(self, value):
        if not (1 <= len(value) <= 3):
            raise serializers.ValidationError("Mission must have between 1 and 3 targets.")
        return value

    def create(self, validated_data):
        targets_data = validated_data.pop('targets')
        mission = Mission.objects.create(completed=validated_data.get('completed', False))
        for target_data in targets_data:
            Target.objects.create(mission=mission, **target_data)
        return mission


class MissionAssignCatSerializer(serializers.Serializer):
    cat_id = serializers.IntegerField()