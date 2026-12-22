from django.test import TestCase


class HomeViewTests(TestCase):
    def test_home_route_displays_site_brand(self):
        response = self.client.get('/recipes/')

        self.assertContains(response, 'Receitas da Casa')

    def test_home_route_includes_footer(self):
        response = self.client.get('/recipes/')

        self.assertContains(response, 'Receitas simples, momentos especiais.')

    def test_home_route_uses_site_favicon(self):
        response = self.client.get('/recipes/')

        self.assertContains(response, 'href="/static/recipes/utensils-solid.png"')
