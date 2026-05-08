# -*- coding: utf-8 -*-
import os
import sys
import django

sys.stdout.reconfigure(encoding='utf-8')

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hw4.settings')
django.setup()

from horse_tours.models import HorseTour
from decimal import Decimal

tours_data = [
    {
        'title': 'Горный рассвет',
        'horse_name': 'Буцефал',
        'breed': 'Ахалтекинец',
        'duration_hours': 4,
        'difficulty': 'medium',
        'price': Decimal('1800'),
        'location': 'Бишкек, Ала-Арча',
        'guide_name': 'Азамат Жолдошев',
        'max_participants': 8,
        'description': 'Захватывающий маршрут по горным тропам с видом на ледник. Подъём начинается с рассветом, когда горы окрашиваются в золото. Опыт верховой езды приветствуется.',
        'is_available': True,
    },
    {
        'title': 'Степной ветер',
        'horse_name': 'Тулпар',
        'breed': 'Кыргызская',
        'duration_hours': 6,
        'difficulty': 'easy',
        'price': Decimal('1200'),
        'location': 'Чуйская долина',
        'guide_name': 'Бекжан Осмонов',
        'max_participants': 12,
        'description': 'Прогулка по бескрайним кыргызским степям на выносливых лошадях. Идеально для начинающих — спокойный темп, живописные пейзажи.',
        'is_available': True,
    },
    {
        'title': 'Ущелье дракона',
        'horse_name': 'Огонь',
        'breed': 'Арабская',
        'duration_hours': 8,
        'difficulty': 'hard',
        'price': Decimal('3500'),
        'location': 'Ош, Сулайман-Тоо',
        'guide_name': 'Руслан Дуйшеев',
        'max_participants': 5,
        'description': 'Экстремальный маршрут по горным ущельям для опытных всадников. Крутые спуски, скалистые перевалы. Только для профессионалов!',
        'is_available': True,
    },
    {
        'title': 'Лесная прогулка',
        'horse_name': 'Снежок',
        'breed': 'Орловский рысак',
        'duration_hours': 2,
        'difficulty': 'easy',
        'price': Decimal('700'),
        'location': 'Бишкек, Ботанический сад',
        'guide_name': 'Айгерим Мамытбекова',
        'max_participants': 15,
        'description': 'Лёгкая прогулка по тенистым лесным тропам. Отличный выбор для семей с детьми и новичков. Лошади спокойные и послушные.',
        'is_available': True,
    },
    {
        'title': 'Ночь у костра',
        'horse_name': 'Карлыгаш',
        'breed': 'Донская',
        'duration_hours': 12,
        'difficulty': 'medium',
        'price': Decimal('4500'),
        'location': 'Иссык-Куль, Каракол',
        'guide_name': 'Дамир Алиев',
        'max_participants': 6,
        'description': 'Вечерний выезд с ночёвкой в юрте. Ужин у костра, звёздное небо и рассвет в горах. Незабываемый опыт в духе кыргызских кочевников.',
        'is_available': True,
    },
    {
        'title': 'Зимний след',
        'horse_name': 'Мороз',
        'breed': 'Владимирский тяжеловоз',
        'duration_hours': 3,
        'difficulty': 'easy',
        'price': Decimal('1500'),
        'location': 'Иссык-Куль, Чолпон-Ата',
        'guide_name': 'Асель Бекова',
        'max_participants': 10,
        'description': 'Зимний тур по заснеженным лесам берега Иссык-Куля. Лошади в упряжи, горячий чай и зимняя сказка в национальном парке.',
        'is_available': False,
    },
]

HorseTour.objects.all().delete()
created = HorseTour.objects.bulk_create([HorseTour(**data) for data in tours_data])
print(f'Создано {len(created)} конных туров!')
for tour in HorseTour.objects.all():
    print(f'  - [{tour.pk}] {tour.title} -- {tour.price} сом')
