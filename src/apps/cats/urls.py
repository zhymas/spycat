from django.urls import path

from src.apps.cats.views import CatListCreateAPIView, CatDetailAPIView

urlpatterns = [
    path('', CatListCreateAPIView.as_view(), name='cat-list'),
    path('<int:cat_id>/', CatDetailAPIView.as_view(), name='cat-detail'),
]