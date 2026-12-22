from django.shortcuts import get_object_or_404, render
from .models import Recipe


def home(request):
    recipes = Recipe.objects.order_by("-created_at")
    return render(request, "recipes/pages/home.html", {"recipes": recipes})


def recipe_detail(request, recipe_id):
    recipe = get_object_or_404(Recipe, pk=recipe_id)
    return render(request, "recipes/pages/recipe_detail.html", {"recipe": recipe})
