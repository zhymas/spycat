from django.urls import path

from src.apps.missions.views import (
    MissionListCreateAPIView,
    MissionDetailAPIView,
    MissionAssignCatAPIView,
    TargetUpdateAPIView,
)

urlpatterns = [
    path('', MissionListCreateAPIView.as_view(), name='mission-list-create'),
    path('<int:mission_id>/', MissionDetailAPIView.as_view(), name='mission-detail'),
    path('<int:mission_id>/assign-cat/', MissionAssignCatAPIView.as_view(), name='mission-assign-cat'),
    path('targets/<int:target_id>/', TargetUpdateAPIView.as_view(), name='target-update'),
]