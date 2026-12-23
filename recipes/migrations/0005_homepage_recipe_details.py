from django.db import migrations


def update_homepage_recipes(apps, schema_editor):
    Recipe = apps.get_model("recipes", "Recipe")

    Recipe.objects.update_or_create(
        title="Bolo de cenoura",
        defaults={
            "description": "Bolo fofinho de cenoura com cobertura de chocolate.",
            "ingredients": (
                "1 xícara de cenoura picada; 3 ovos; 1 xícara de açúcar; "
                "1 xícara de óleo; 1 1/2 xícara de farinha de trigo; "
                "1 colher (sopa) de fermento em pó; 1 lata de leite condensado; "
                "4 colheres (sopa) de chocolate em pó; 1 colher (sopa) de margarina."
            ),
            "instructions": (
                "1. Aqueça o forno a 180 °C e unte uma forma.\n"
                "2. Bata a cenoura, os ovos, o açúcar e o óleo no liquidificador.\n"
                "3. Passe a mistura para uma tigela e incorpore a farinha. "
                "Misture o fermento por último.\n"
                "4. Despeje na forma e asse por cerca de 40 minutos, "
                "até que um palito saia limpo.\n"
                "5. Para a cobertura, cozinhe o leite condensado, o chocolate "
                "e a margarina em fogo baixo, mexendo até engrossar. Espalhe "
                "sobre o bolo depois de assado."
            ),
            "source_url": "https://www.tudogostoso.com.br/receita/36352-bolo-de-cenoura.html",
            "preparation_time": 20,
            "cooking_time": 40,
            "difficulty": "easy",
        },
    )

    Recipe.objects.update_or_create(
        title="Pudim",
        defaults={
            "description": "Pudim de leite condensado com calda de caramelo.",
            "ingredients": (
                "1 xícara de açúcar para a calda; 1 lata de leite condensado; "
                "a mesma medida de leite; 3 ovos."
            ),
            "instructions": (
                "1. Derreta o açúcar em fogo baixo até formar um caramelo dourado. "
                "Espalhe com cuidado no fundo e nas laterais de uma forma de pudim.\n"
                "2. Bata o leite condensado, o leite e os ovos até misturar. "
                "Despeje na forma caramelizada.\n"
                "3. Coloque a forma dentro de uma assadeira com água quente "
                "e asse em banho-maria a 180 °C até firmar, por cerca de 60 minutos.\n"
                "4. Deixe esfriar e leve à geladeira por pelo menos 3 horas. "
                "Passe uma faca na lateral e desenforme."
            ),
            "source_url": "https://panelinha.com.br/receita/pudim-de-leite",
            "preparation_time": 20,
            "cooking_time": 60,
            "difficulty": "medium",
        },
    )


class Migration(migrations.Migration):
    dependencies = [
        ("recipes", "0004_seed_real_recipe"),
    ]

    operations = [
        migrations.RunPython(update_homepage_recipes, migrations.RunPython.noop),
    ]
