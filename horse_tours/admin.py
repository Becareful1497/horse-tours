from django.contrib import admin
from .models import HorseTour


@admin.register(HorseTour)
class HorseTourAdmin(admin.ModelAdmin):
    list_display = ['title', 'horse_name', 'breed', 'difficulty', 'price', 'location', 'is_available', 'created_at']
    list_filter = ['difficulty', 'is_available']
    search_fields = ['title', 'horse_name', 'location', 'guide_name']
    list_editable = ['is_available', 'price']
    readonly_fields = ['created_at']
    fieldsets = (
        ('Основная информация', {
            'fields': ('title', 'description', 'is_available')
        }),
        ('Лошадь', {
            'fields': ('horse_name', 'breed')
        }),
        ('Детали тура', {
            'fields': ('duration_hours', 'difficulty', 'price', 'location', 'guide_name', 'max_participants')
        }),
        ('Дата создания', {
            'fields': ('created_at',)
        }),
    )
