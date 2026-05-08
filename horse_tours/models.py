from django.db import models


class HorseTour(models.Model):
    DIFFICULTY_CHOICES = [
        ('easy', 'Лёгкий'),
        ('medium', 'Средний'),
        ('hard', 'Трудный'),
    ]

    title = models.CharField(max_length=200, verbose_name='Название тура')
    horse_name = models.CharField(max_length=100, verbose_name='Имя лошади')
    breed = models.CharField(max_length=100, verbose_name='Порода лошади')
    duration_hours = models.PositiveIntegerField(verbose_name='Длительность (часы)')
    difficulty = models.CharField(
        max_length=10,
        choices=DIFFICULTY_CHOICES,
        default='easy',
        verbose_name='Сложность'
    )
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Цена (сом)')
    location = models.CharField(max_length=200, verbose_name='Место проведения')
    guide_name = models.CharField(max_length=100, verbose_name='Инструктор')
    max_participants = models.PositiveIntegerField(verbose_name='Макс. участников')
    description = models.TextField(verbose_name='Описание')
    is_available = models.BooleanField(default=True, verbose_name='Доступен')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')

    class Meta:
        verbose_name = 'Конный тур'
        verbose_name_plural = 'Конные туры'
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def get_difficulty_display_class(self):
        return {
            'easy': 'easy',
            'medium': 'medium',
            'hard': 'hard',
        }.get(self.difficulty, 'easy')
