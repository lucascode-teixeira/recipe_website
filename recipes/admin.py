from django.contrib import admin
from .models import Recipe


@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "difficulty",
        "preparation_time",
        "cooking_time",
        "created_at",
    )
    list_filter = ("difficulty", "created_at")
    search_fields = ("title", "description", "ingredients")
    ordering = ("title",)
