from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class ServiceRequest(models.Model):
    STATUS_CHOICES = [
        ('new', 'Новая'),
        ('in_progress', 'В работе'),
        ('completed', 'Выполнена'),
        ('cancelled', 'Отменена'),
    ]
    
    CATEGORY_CHOICES = [
        ('water', 'Водоснабжение'),
        ('electricity', 'Электроснабжение'),
        ('heating', 'Отопление'),
        ('trash', 'Вывоз мусора'),
        ('cleaning', 'Уборка территории'),
        ('other', 'Другое'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    full_name = models.CharField(max_length=200, verbose_name='ФИО')
    phone = models.CharField(max_length=20, verbose_name='Телефон')
    email = models.EmailField(blank=True, verbose_name='Email')
    address = models.CharField(max_length=300, verbose_name='Адрес')
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, verbose_name='Категория')
    description = models.TextField(verbose_name='Описание проблемы')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new', verbose_name='Статус')
    created_at = models.DateTimeField(default=timezone.now, verbose_name='Дата создания')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата обновления')
    
    
    class Meta:
        verbose_name = 'Заявка'
        verbose_name_plural = 'Заявки'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Заявка #{self.id} от {self.full_name}"

class Payment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    account_number = models.CharField(max_length=50, verbose_name='Лицевой счет')
    amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Сумма')
    period = models.DateField(verbose_name='Период оплаты')
    payment_date = models.DateTimeField(default=timezone.now, verbose_name='Дата оплаты')
    is_paid = models.BooleanField(default=False, verbose_name='Оплачено')
    transaction_id = models.CharField(max_length=100, blank=True, verbose_name='ID транзакции')
    
    class Meta:
        verbose_name = 'Платеж'
        verbose_name_plural = 'Платежи'
        ordering = ['-payment_date']
    
    def __str__(self):
        return f"Платеж {self.amount} руб. - {self.account_number}"

class ContactMessage(models.Model):
    name = models.CharField(max_length=200, verbose_name='Имя')
    email = models.EmailField(verbose_name='Email')
    subject = models.CharField(max_length=300, verbose_name='Тема')
    message = models.TextField(verbose_name='Сообщение')
    created_at = models.DateTimeField(default=timezone.now, verbose_name='Дата отправки')
    is_processed = models.BooleanField(default=False, verbose_name='Обработано')
    
    class Meta:
        verbose_name = 'Сообщение'
        verbose_name_plural = 'Сообщения'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Сообщение от {self.name} - {self.subject}"

class Service(models.Model):
    name = models.CharField(max_length=200, verbose_name='Название услуги')
    description = models.TextField(verbose_name='Описание')
    icon_class = models.CharField(max_length=50, verbose_name='Класс иконки')
    is_active = models.BooleanField(default=True, verbose_name='Активна')
    order = models.IntegerField(default=0, verbose_name='Порядок отображения')
    
    class Meta:
        verbose_name = 'Услуга'
        verbose_name_plural = 'Услуги'
        ordering = ['order']
    
    def __str__(self):
        return self.name
    


