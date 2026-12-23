from django.shortcuts import get_object_or_404, render
from django.db.models import Q

from .models import Recipe


def home(request):
    query = request.GET.get("q", "").strip()
    recipes = Recipe.objects.all()

    if query:
        recipes = recipes.filter(
            Q(title__icontains=query)
            | Q(description__icontains=query)
            | Q(ingredients__icontains=query)
        )

    recipes = recipes.order_by("-created_at")
    return render(
        request,
        "recipes/pages/home.html",
        {"recipes": recipes, "query": query},
    )


def recipe_detail(request, recipe_id):
    recipe = get_object_or_404(Recipe, pk=recipe_id)
    return render(request, "recipes/pages/recipe_detail.html", {"recipe": recipe})
