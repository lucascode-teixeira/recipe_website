from django.db import migrations


def add_lasagna_recipe(apps, schema_editor):
    Recipe = apps.get_model("recipes", "Recipe")
    Recipe.objects.get_or_create(
        title="Lasanha clássica com carne",
        defaults={
            "description": (
                "Lasanha em camadas com linguiça italiana, carne moída, "
                "molho de tomate e queijos."
            ),
            "ingredients": (
                "450 g de linguiça italiana; 340 g de carne moída magra; "
                "1/2 xícara de cebola picada; 2 dentes de alho; "
                "1 lata (794 g) de tomate triturado; 2 latas (184 g cada) "
                "de molho de tomate; 2 latas (170 g cada) de extrato de tomate; "
                "1/2 xícara de água; 2 colheres de sopa de açúcar; "
                "4 colheres de sopa de salsa fresca picada; 1 1/2 colher de "
                "chá de manjericão seco; sal; 1 colher de chá de tempero italiano; "
                "1/2 colher de chá de sementes de erva-doce; pimenta-do-reino; "
                "12 folhas de massa para lasanha; 450 g de ricota; 1 ovo; "
                "340 g de muçarela fatiada; 3/4 de xícara de parmesão ralado."
            ),
            "instructions": (
                "1. Doure a linguiça, a carne, a cebola e o alho. "
                "Acrescente os tomates, o molho, o extrato, a água e os "
                "temperos; cozinhe em fogo baixo por cerca de 90 minutos.\n"
                "2. Cozinhe a massa conforme as instruções da embalagem e "
                "escorra. Misture a ricota com o ovo, parte da salsa e uma "
                "pitada de sal.\n"
                "3. Em uma travessa, alterne molho, massa, mistura de ricota, "
                "muçarela e parmesão. Repita as camadas e finalize com queijo.\n"
                "4. Cubra com papel-alumínio e asse a 190 °C por 25 minutos. "
                "Retire o papel e asse por mais 25 minutos. Descanse por "
                "15 minutos antes de servir."
            ),
            "source_url": "https://www.allrecipes.com/recipe/23600/worlds-best-lasagna/",
            "preparation_time": 30,
            "cooking_time": 150,
            "difficulty": "medium",
        },
    )


class Migration(migrations.Migration):

    dependencies = [
        ("recipes", "0003_recipe_preparation_and_cooking_times"),
    ]

    operations = [
        migrations.RunPython(add_lasagna_recipe, migrations.RunPython.noop),
    ]
