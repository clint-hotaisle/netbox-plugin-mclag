from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('netbox_plugin_mclag', '0002_alter_mcdomain_options_alter_mclag_options_and_more'),
    ]

    operations = [
        migrations.AlterModelOptions(
            name='mcdomain',
            options={
                'ordering': ('name', 'pk'),
                'verbose_name': 'Multi-Chassis Domain',
                'verbose_name_plural': 'Multi-Chassis Domains',
            },
        ),
        migrations.AlterModelOptions(
            name='mclag',
            options={
                'ordering': ('name', 'pk'),
                'verbose_name': 'Multi-Chassis Link Aggregation Group',
                'verbose_name_plural': 'Multi-Chassis Link Aggregation Groups',
            },
        ),
    ]
