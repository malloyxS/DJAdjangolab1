from django.core.management.base import BaseCommand

from hello.models import Category, Clothes, Collection


class Command(BaseCommand):
    help = 'Заполняет базу тестовыми данными для магазина силовых скафандров'

    def handle(self, *args, **options):
        categories = {
            'Корпусные элементы': 'Титановые сегменты корпуса и защитные панели',
            'Силовые приводы': 'Гидравлические и электромеханические приводы',
            'Энергоблоки': 'Аккумуляторные модули и системы питания',
            'Сенсорные модули': 'Датчики нагрузки и системы обратной связи',
        }
        cat_objs = {}
        for name, desc in categories.items():
            cat_objs[name], _ = Category.objects.get_or_create(
                name=name,
                defaults={'description': desc},
            )

        collections = {
            'Марс-Explorer': 'Исследовательская серия для экстремальных условий',
            'Титан-Heavy': 'Промышленная серия повышенной грузоподъёмности',
            'Орбита-Light': 'Облегчённая серия для орбитальных работ',
        }
        col_objs = {}
        for name, desc in collections.items():
            col_objs[name], _ = Collection.objects.get_or_create(
                name=name,
                defaults={'description': desc},
            )

        items = [
            ('Титановый сегмент корпуса TX-100', 245000, 185, 'Корпусные элементы', ['Титан-Heavy', 'Марс-Explorer']),
            ('Гидропривод HP-42', 189000, 180, 'Силовые приводы', ['Титан-Heavy']),
            ('Литий-ионный блок LiPower 8kW', 156000, 175, 'Энергоблоки', ['Марс-Explorer', 'Орбита-Light']),
            ('Датчик нагрузки LoadSense Pro', 42000, 170, 'Сенсорные модули', ['Орбита-Light']),
            ('Крепление плечевого модуля SH-7', 78000, 182, 'Корпусные элементы', ['Титан-Heavy']),
        ]

        for name, price, size, cat_name, col_names in items:
            item, created = Clothes.objects.get_or_create(
                name=name,
                defaults={
                    'price': price,
                    'size': size,
                    'category': cat_objs[cat_name],
                    'is_exists': True,
                },
            )
            if created:
                item.collection.set([col_objs[c] for c in col_names])

        self.stdout.write(self.style.SUCCESS('Тестовые данные добавлены.'))
