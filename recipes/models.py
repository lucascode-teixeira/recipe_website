from django.db import models


class Recipe(models.Model):
    class Difficulty(models.TextChoices):
        EASY = "easy", "Fácil"
        MEDIUM = "medium", "Média"
        HARD = "hard", "Difícil"

    title = models.CharField(max_length=200)
    description = models.TextField()
    ingredients = models.TextField()
    instructions = models.TextField()
    source_url = models.URLField(blank=True, help_text="Link da receita original ou da referência")
    preparation_time = models.PositiveIntegerField(help_text="Tempo de preparo em minutos")
    cooking_time = models.PositiveIntegerField(help_text="Tempo de cozimento em minutos")
    difficulty = models.CharField(max_length=10, choices=Difficulty.choices, default=Difficulty.EASY)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
