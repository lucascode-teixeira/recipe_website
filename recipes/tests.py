from django.test import TestCase
from django.urls import reverse

from .models import Recipe


class HomeViewTests(TestCase):
    def test_home_route_displays_site_brand(self):
        response = self.client.get('/recipes/')

        self.assertContains(response, 'Receitas da Casa')

    def test_home_route_includes_footer(self):
        response = self.client.get('/recipes/')

        self.assertContains(response, 'Receitas simples, momentos especiais.')

    def test_home_route_uses_site_favicon(self):
        response = self.client.get('/recipes/')

        self.assertContains(response, 'href="/static/recipes/favicon-receitas.png"')

    def test_recipe_pages_display_preparation_and_cooking_times(self):
        recipe = Recipe.objects.create(
            title="Lasanha caseira",
            description="Uma lasanha de carne preparada em camadas.",
            ingredients="Massa, carne, molho de tomate e queijos.",
            instructions="Prepare o molho, monte as camadas e asse.",
            preparation_time=30,
            cooking_time=150,
        )

        home_response = self.client.get(reverse('home'))
        detail_response = self.client.get(reverse('recipe_detail', args=[recipe.pk]))

        self.assertContains(home_response, 'Preparo: 30 min')
        self.assertContains(home_response, 'Cozimento: 150 min')
        self.assertContains(detail_response, 'Preparo: 30 min')
        self.assertContains(detail_response, 'Cozimento: 150 min')
