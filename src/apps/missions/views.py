from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView
from drf_spectacular.utils import extend_schema

from src.apps.cats.models import Cat
from src.apps.missions.models import Mission, Target
from src.apps.missions.serializers import (
    MissionSerializer,
    MissionCreateSerializer,
    TargetUpdateSerializer,
    MissionAssignCatSerializer,
)


class MissionListCreateAPIView(APIView):
    @extend_schema(
        summary="List missions",
        responses=MissionSerializer(many=True),
    )
    def get(self, request: Request) -> Response:
        missions = Mission.objects.all().prefetch_related("targets", "cat")
        serializer = MissionSerializer(missions, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @extend_schema(
        summary="Create mission with targets",
        request=MissionCreateSerializer,
        responses=MissionSerializer,
    )
    def post(self, request: Request) -> Response:
        serializer = MissionCreateSerializer(data=request.data)
        if serializer.is_valid():
            mission = serializer.save()
            return Response(MissionSerializer(mission).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class MissionDetailAPIView(APIView):
    @extend_schema(
        summary="Get mission",
        responses=MissionSerializer,
    )
    def get(self, request: Request, mission_id: int) -> Response:
        mission = get_object_or_404(Mission.objects.prefetch_related("targets", "cat"), pk=mission_id)
        serializer = MissionSerializer(mission)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @extend_schema(
        summary="Delete mission",
        responses={204: None},
    )
    def delete(self, request: Request, mission_id: int) -> Response:
        mission = get_object_or_404(Mission, pk=mission_id)
        if mission.cat is not None:
            return Response(
                {"detail": "Mission assigned to a cat cannot be deleted."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        mission.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class MissionAssignCatAPIView(APIView):
    @extend_schema(
        summary="Assign cat to mission",
        request=MissionAssignCatSerializer,
        responses=MissionSerializer,
    )
    def post(self, request: Request, mission_id: int) -> Response:
        mission = get_object_or_404(Mission, pk=mission_id)
        cat_id = request.data.get("cat_id")
        if cat_id is None:
            return Response({"detail": "cat_id is required."}, status=status.HTTP_400_BAD_REQUEST)

        cat = get_object_or_404(Cat, pk=cat_id)

        if Mission.objects.filter(cat=cat, completed=False).exclude(pk=mission.pk).exists():
            return Response(
                {"detail": "This cat already has an active mission."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        mission.cat = cat
        mission.save(update_fields=["cat"])
        return Response(MissionSerializer(mission).data, status=status.HTTP_200_OK)


class TargetUpdateAPIView(APIView):
    @extend_schema(
        summary="Update mission target",
        request=TargetUpdateSerializer,
        responses=TargetUpdateSerializer,
    )
    def patch(self, request: Request, target_id: int) -> Response:
        target = get_object_or_404(Target.objects.select_related("mission"), pk=target_id)
        mission = target.mission

        if target.completed or mission.completed:
            if "notes" in request.data or "completed" in request.data:
                return Response(
                    {"detail": "Target or mission is completed; notes and completion cannot be modified."},
                    status=status.HTTP_400_BAD_REQUEST,
                )

        serializer = TargetUpdateSerializer(target, data=request.data, partial=True)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        serializer.save()

        target.refresh_from_db()
        if target.completed and not mission.completed:
            if not mission.targets.filter(completed=False).exists():
                mission.completed = True
                mission.save(update_fields=["completed"])

        return Response(TargetUpdateSerializer(target).data, status=status.HTTP_200_OK)