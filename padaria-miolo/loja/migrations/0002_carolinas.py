from django.db import migrations


def substituir_croissant(apps, schema_editor):
    produto = apps.get_model("loja", "Produto")
    produto.objects.using(schema_editor.connection.alias).filter(
        pk=2, nome="Croissant de manteiga", categoria="paes",
    ).update(
        nome="Carolinas",
        descricao="Massa leve recheada com doce de leite e coberta com chocolate.",
        categoria="doces",
    )


def restaurar_croissant(apps, schema_editor):
    produto = apps.get_model("loja", "Produto")
    produto.objects.using(schema_editor.connection.alias).filter(
        pk=2,
        nome="Carolinas",
        descricao="Massa leve recheada com doce de leite e coberta com chocolate.",
        categoria="doces",
    ).update(
        nome="Croissant de manteiga",
        descricao="Massa folhada, leve e dourada.",
        categoria="paes",
    )


class Migration(migrations.Migration):
    dependencies = [("loja", "0001_initial")]

    operations = [migrations.RunPython(substituir_croissant, restaurar_croissant)]
