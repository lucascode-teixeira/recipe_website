from django import forms

from .models import Recipe


class RecipeForm(forms.ModelForm):
    class Meta:
        model = Recipe
        fields = [
            "title",
            "description",
            "ingredients",
            "instructions",
            "source_url",
            "preparation_time",
            "cooking_time",
            "difficulty",
        ]
        labels = {
            "title": "Nome da receita",
            "description": "Descrição",
            "ingredients": "Ingredientes",
            "instructions": "Modo de preparo",
            "source_url": "Link de referência",
            "preparation_time": "Tempo de preparo (minutos)",
            "cooking_time": "Tempo de cozimento (minutos)",
            "difficulty": "Dificuldade",
        }
        widgets = {
            "description": forms.Textarea(attrs={"rows": 3}),
            "ingredients": forms.Textarea(attrs={"rows": 6}),
            "instructions": forms.Textarea(attrs={"rows": 8}),
            "source_url": forms.URLInput(attrs={"placeholder": "https://exemplo.com/receita"}),
        }
