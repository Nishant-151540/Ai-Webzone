from django.db.models import Count, Q
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, viewsets

from .filters import ToolFilter
from .models import Category, Tag, Tool
from .serializers import (
    CategorySerializer,
    TagSerializer,
    ToolDetailSerializer,
    ToolListSerializer,
)


class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = CategorySerializer
    lookup_field = "slug"
    pagination_class = None

    def get_queryset(self):
        return (
            Category.objects.filter(is_active=True)
            .annotate(tool_count=Count("tools", filter=Q(tools__is_active=True)))
            .order_by("sort_order", "name")
        )


class TagViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = TagSerializer
    lookup_field = "slug"
    pagination_class = None
    queryset = Tag.objects.all().order_by("name")


class ToolViewSet(viewsets.ReadOnlyModelViewSet):
    lookup_field = "slug"
    filter_backends = (
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    )
    filterset_class = ToolFilter
    search_fields = ("name", "tagline", "description", "tags__name", "category__name")
    ordering_fields = ("name", "created_at", "updated_at", "view_count")
    ordering = ("name",)

    def get_queryset(self):
        return (
            Tool.objects.filter(is_active=True, category__is_active=True)
            .select_related("category")
            .prefetch_related("tags")
            .distinct()
        )

    def get_serializer_class(self):
        if self.action == "retrieve":
            return ToolDetailSerializer
        return ToolListSerializer
