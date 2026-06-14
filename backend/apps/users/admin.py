from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User


@admin.register(User)
class ToolworldUserAdmin(UserAdmin):
    list_display = ("email", "username", "full_name", "plan", "is_verified", "is_staff")
    list_filter = ("plan", "is_verified", "is_staff", "is_active")
    search_fields = ("email", "username", "full_name")
    fieldsets = UserAdmin.fieldsets + (
        (
            "Toolworld",
            {
                "fields": (
                    "full_name",
                    "avatar",
                    "plan",
                    "preferred_language",
                    "ai_searches_today",
                    "is_verified",
                )
            },
        ),
    )
