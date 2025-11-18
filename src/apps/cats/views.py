from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.request import Request
from drf_spectacular.utils import extend_schema

from src.apps.cats.models import Cat
from src.apps.cats.serializers import CatSerializer, CatUpdateSerializer
from src.apps.cats.repository.cats_repository import CatsRepository
from src.services.cat_breeds.dependencies.cat_breeds_service import cat_breeds_service


class CatListCreateAPIView(APIView):
    def __init__(self, **kwargs):
        self.cats_repository = CatsRepository()
        self.cat_breeds_service = cat_breeds_service()
        super().__init__(**kwargs)

    @extend_schema(
        summary="List spy cats",
        responses=CatSerializer(many=True),
    )
    def get(self, request: Request) -> Response:
        cats = self.cats_repository.get_all_cats()
        serializer = CatSerializer(cats, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @extend_schema(
        summary="Create spy cat",
        request=CatSerializer,
        responses=CatSerializer,
    )
    def post(self, request: Request) -> Response:
        breed = request.data.get("breed")
        if not breed:
            return Response({"detail": "Field 'breed' is required."}, status=status.HTTP_400_BAD_REQUEST)

        cat_breeds_response = self.cat_breeds_service.get_cat_breeds()
        if not self.cat_breeds_service.if_exists(breed, cat_breeds_response):
            return Response({"detail": "There is no such breed"}, status=status.HTTP_400_BAD_REQUEST)

        serializer = CatSerializer(data=request.data)
        if serializer.is_valid():
            self.cats_repository.create_cat(serializer.validated_data)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CatDetailAPIView(APIView):
    def __init__(self, **kwargs):
        self.cats_repository = CatsRepository()
        super().__init__(**kwargs)

    @extend_schema(
        summary="Get spy cat",
        responses=CatSerializer,
    )
    def get(self, request: Request, cat_id: int) -> Response:
        try:
            cat = self.cats_repository.get_cat_by_id(cat_id)
        except Cat.DoesNotExist:
            return Response({"detail": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = CatSerializer(cat)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @extend_schema(
        summary="Update spy cat salary",
        request=CatUpdateSerializer,
        responses=CatUpdateSerializer,
    )
    def put(self, request: Request, cat_id: int) -> Response:
        serializer = CatUpdateSerializer(data=request.data)
        if serializer.is_valid():
            try:
                self.cats_repository.update_salary(
                    cat_id,
                    serializer.validated_data["salary"],
                )
            except Cat.DoesNotExist:
                return Response({"detail": "Not found"}, status=status.HTTP_404_NOT_FOUND)
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @extend_schema(
        summary="Delete spy cat",
        responses={204: None},
    )
    def delete(self, request: Request, cat_id: int) -> Response:
        try:
            self.cats_repository.delete_cat(cat_id)
        except Cat.DoesNotExist:
            return Response({"detail": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        return Response(status=status.HTTP_204_NO_CONTENT)