from django import forms
from .models import HorseTour


class HorseTourForm(forms.ModelForm):
    class Meta:
        model = HorseTour
        fields = [
            'title', 'horse_name', 'breed', 'duration_hours',
            'difficulty', 'price', 'location', 'guide_name',
            'max_participants', 'description', 'is_available',
        ]
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Например: Горный рассвет'
            }),
            'horse_name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Например: Буцефал'
            }),
            'breed': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Например: Ахалтекинец'
            }),
            'duration_hours': forms.NumberInput(attrs={
                'class': 'form-input',
                'placeholder': 'Например: 4',
                'min': 1,
                'max': 72,
            }),
            'difficulty': forms.Select(attrs={'class': 'form-select'}),
            'price': forms.NumberInput(attrs={
                'class': 'form-input',
                'placeholder': 'Например: 1500',
                'min': 0,
                'step': '50',
            }),
            'location': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Например: Бишкек, Ала-Арча'
            }),
            'guide_name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Например: Азамат Жолдошев'
            }),
            'max_participants': forms.NumberInput(attrs={
                'class': 'form-input',
                'placeholder': 'Например: 10',
                'min': 1,
                'max': 50,
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-textarea',
                'placeholder': 'Опишите маршрут, особенности тура...',
                'rows': 5,
            }),
            'is_available': forms.CheckboxInput(attrs={'class': 'form-checkbox'}),
        }
        labels = {
            'title': 'Название тура',
            'horse_name': 'Имя лошади',
            'breed': 'Порода лошади',
            'duration_hours': 'Длительность (часы)',
            'difficulty': 'Сложность',
            'price': 'Цена (сом)',
            'location': 'Место проведения',
            'guide_name': 'Инструктор',
            'max_participants': 'Макс. участников',
            'description': 'Описание тура',
            'is_available': 'Доступен для бронирования',
        }

    def clean_price(self):
        price = self.cleaned_data.get('price')
        if price is not None and price < 0:
            raise forms.ValidationError('Цена не может быть отрицательной.')
        return price

    def clean_duration_hours(self):
        hours = self.cleaned_data.get('duration_hours')
        if hours is not None and hours < 1:
            raise forms.ValidationError('Длительность должна быть не менее 1 часа.')
        return hours

    def clean_max_participants(self):
        participants = self.cleaned_data.get('max_participants')
        if participants is not None and participants < 1:
            raise forms.ValidationError('Количество участников должно быть не менее 1.')
        return participants
