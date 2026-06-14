import django_filters

from .models import Tool


class ToolFilter(django_filters.FilterSet):
    category = django_filters.CharFilter(field_name="category__slug")
    tag = django_filters.CharFilter(field_name="tags__slug")
    is_featured = django_filters.BooleanFilter()

    class Meta:
        model = Tool
        fields = ("category", "pricing_type", "tag", "is_featured")
