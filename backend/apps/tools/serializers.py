from rest_framework import serializers

from .models import Category, Tag, Tool


class CategorySerializer(serializers.ModelSerializer):
    tool_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Category
        fields = (
            "id",
            "name",
            "slug",
            "description",
            "icon",
            "tool_count",
            "sort_order",
        )


class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ("id", "name", "slug")


class ToolCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ("name", "slug")


class ToolListSerializer(serializers.ModelSerializer):
    category = ToolCategorySerializer(read_only=True)

    class Meta:
        model = Tool
        fields = (
            "id",
            "name",
            "slug",
            "category",
            "tagline",
            "pricing_type",
            "logo_url",
            "is_featured",
        )


class ToolDetailSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    tags = TagSerializer(many=True, read_only=True)

    class Meta:
        model = Tool
        fields = (
            "id",
            "name",
            "slug",
            "category",
            "tags",
            "tagline",
            "description",
            "website_url",
            "logo_url",
            "pricing_type",
            "starting_price",
            "currency",
            "is_featured",
            "view_count",
            "created_at",
            "updated_at",
        )
