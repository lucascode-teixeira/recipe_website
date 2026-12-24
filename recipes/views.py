from django.shortcuts import get_object_or_404, redirect, render
from django.db.models import Q

from .forms import RecipeForm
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


def recipe_create(request):
    if request.method == "POST":
        form = RecipeForm(request.POST)
        if form.is_valid():
            recipe = form.save()
            return redirect("recipe_detail", recipe_id=recipe.pk)
    else:
        form = RecipeForm()

    return render(
        request,
        "recipes/pages/recipe_form.html",
        {"form": form, "is_editing": False},
    )


def recipe_update(request, recipe_id):
    recipe = get_object_or_404(Recipe, pk=recipe_id)

    if request.method == "POST":
        form = RecipeForm(request.POST, instance=recipe)
        if form.is_valid():
            form.save()
            return redirect("recipe_detail", recipe_id=recipe.pk)
    else:
        form = RecipeForm(instance=recipe)

    return render(
        request,
        "recipes/pages/recipe_form.html",
        {"form": form, "recipe": recipe, "is_editing": True},
    )
