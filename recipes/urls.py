from django.urls import path

from . import views

urlpatterns = [
    path("recipes/", views.home, name="home"),
    path("recipes/new/", views.recipe_create, name="recipe_create"),
    path("recipes/<int:recipe_id>/", views.recipe_detail, name="recipe_detail"),
    path("recipes/<int:recipe_id>/edit/", views.recipe_update, name="recipe_update"),
]
