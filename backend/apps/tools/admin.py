from django.contrib import admin

from .models import Category, Tag, Tool


@admin.action(description="Mark selected tools active")
def mark_tools_active(modeladmin, request, queryset):
    queryset.update(is_active=True)


@admin.action(description="Mark selected tools inactive")
def mark_tools_inactive(modeladmin, request, queryset):
    queryset.update(is_active=False)


@admin.action(description="Mark selected tools featured")
def mark_tools_featured(modeladmin, request, queryset):
    queryset.update(is_featured=True)


@admin.action(description="Remove featured status")
def remove_tools_featured(modeladmin, request, queryset):
    queryset.update(is_featured=False)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "is_active", "sort_order", "created_at")
    list_filter = ("is_active",)
    search_fields = ("name", "description")
    prepopulated_fields = {"slug": ("name",)}
    ordering = ("sort_order", "name")


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "created_at")
    search_fields = ("name",)
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Tool)
class ToolAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "category",
        "pricing_type",
        "is_featured",
        "is_active",
        "view_count",
        "updated_at",
    )
    list_filter = ("category", "pricing_type", "is_featured", "is_active")
    search_fields = ("name", "tagline", "description")
    prepopulated_fields = {"slug": ("name",)}
    filter_horizontal = ("tags",)
    actions = [
        mark_tools_active,
        mark_tools_inactive,
        mark_tools_featured,
        remove_tools_featured,
    ]
