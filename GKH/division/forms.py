from django import forms
from .models import ServiceRequest, Payment, ContactMessage

class ServiceRequestForm(forms.ModelForm):
    class Meta:
        model = ServiceRequest
        fields = ['full_name', 'phone', 'email', 'address', 'category', 'description']
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Введите ваше ФИО'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+7 (999) 123-45-67'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'example@mail.ru'}),
            'address': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Введите полный адрес'}),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'Подробно опишите проблему'}),
        }
        labels = {
            'full_name': 'ФИО',
            'phone': 'Телефон',
            'email': 'Email',
            'address': 'Адрес',
            'category': 'Категория проблемы',
            'description': 'Описание проблемы',
        }

class PaymentForm(forms.ModelForm):
    card_number = forms.CharField(max_length=19, label='Номер карты', widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': '0000 0000 0000 0000'
    }))
    expiry_date = forms.CharField(max_length=5, label='Срок действия', widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'ММ/ГГ'
    }))
    cvv = forms.CharField(max_length=3, label='CVV', widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': '000'
    }))
    
    class Meta:
        model = Payment
        fields = ['account_number', 'amount', 'period']
        widgets = {
            'account_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Введите лицевой счет'}),
            'amount': forms.NumberInput(attrs={'class': 'form-control', 'min': '1', 'step': '0.01'}),
            'period': forms.DateInput(attrs={'class': 'form-control', 'type': 'month'}),
        }
        labels = {
            'account_number': 'Лицевой счет',
            'amount': 'Сумма оплаты (руб.)',
            'period': 'Период оплаты',
        }

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Введите ваше имя'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'example@mail.ru'}),
            'subject': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Тема сообщения'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'Ваше сообщение'}),
        }
        labels = {
            'name': 'Ваше имя',
            'email': 'Ваш email',
            'subject': 'Тема',
            'message': 'Сообщение',
        }