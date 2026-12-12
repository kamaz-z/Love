from django.db import migrations, models


def convert_categories_to_lists(apps, schema_editor):
    Moment = apps.get_model('main', 'Moment')
    for moment in Moment.objects.all():
        value = moment.category
        if isinstance(value, str):
            moment.category_items = [value]
        else:
            moment.category_items = list(value) if value else []
        moment.save(update_fields=['category_items'])


def convert_lists_to_category(apps, schema_editor):
    Moment = apps.get_model('main', 'Moment')
    for moment in Moment.objects.all():
        values = moment.category_items
        moment.category = values[0] if values else 'default'
        moment.save(update_fields=['category'])


class Migration(migrations.Migration):
    dependencies = [
        ('main', '0003_momentphoto'),
    ]

    operations = [
        migrations.AddField(
            model_name='moment',
            name='category_items',
            field=models.JSONField(default=list),
        ),
        migrations.RunPython(
            convert_categories_to_lists,
            convert_lists_to_category,
        ),
        migrations.RemoveField(
            model_name='moment',
            name='category',
        ),
        migrations.RenameField(
            model_name='moment',
            old_name='category_items',
            new_name='category',
        ),
    ]
