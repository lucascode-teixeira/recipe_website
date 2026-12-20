from django.test import TestCase


class HomeViewTests(TestCase):
    def test_home_route_returns_welcome_message(self):
        response = self.client.get('/recipes/')

        self.assertContains(response, 'Bem-vindo ao site de receitas!')
