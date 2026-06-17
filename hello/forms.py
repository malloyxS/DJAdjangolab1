from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

from .models import Clothes


class RegisterForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        fields = ('username', 'password1', 'password2')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control form-input-text'


class LoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs['class'] = 'form-control form-input-text'
        self.fields['password'].widget.attrs['class'] = 'form-control form-input-text'

9
class ClothesForm(forms.ModelForm):
    class Meta:
        model = Clothes
        fields = [
            'name',
            'price',
            'size',
            'photo',
            'is_exists',
            'category',
            'collection',
        ]
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control form-input-text',
                'placeholder': 'Например: Гидропривод HP-42',
            }),
            'price': forms.NumberInput(attrs={
                'class': 'form-control form-input-number',
                'step': '0.01',
                'min': '0',
                'placeholder': '189000.00',
            }),
            'size': forms.NumberInput(attrs={
                'class': 'form-control form-input-number',
                'min': '150',
                'max': '220',
                'placeholder': '180',
            }),
            'photo': forms.ClearableFileInput(attrs={
                'class': 'form-control form-input-file',
            }),
            'is_exists': forms.CheckboxInput(attrs={
                'class': 'form-check-input form-input-checkbox',
            }),
            'category': forms.Select(attrs={
                'class': 'form-control form-input-select',
            }),
            'collection': forms.SelectMultiple(attrs={
                'class': 'form-control form-input-multiselect',
                'size': '4',
            }),
        }
        labels = {
            'name': 'Наименование комплектующего',
            'price': 'Цена (руб.)',
            'size': 'Размер (рост, см)',
            'photo': 'Фотография',
            'is_exists': 'В наличии на складе',
            'category': 'Категория',
            'collection': 'Коллекции (серии скафандров)',
        }
