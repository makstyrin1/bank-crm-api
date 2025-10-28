from django.db import models
from django.core.validators import MinLengthValidator


# Модель клиента банка
class Customer(models.Model):
    inn = models.CharField(
        max_length=12,
        unique=True,
        validators=[MinLengthValidator(10)],
        help_text='ИНН клиента (10 цифр для физлица, 12 для юрлица)'
        )
    full_name = models.CharField(
        max_length=255,
        help_text='Полное имя или наиминование организации'
        )
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.full_name} ({self.inn})'
    
    class Meta:
        verbose_name = 'Клиент'
        verbose_name_plural = 'Клиенты'

# Модель банковского счета связь с клиентом
class Account(models.Model):
    ACCOUNT_TYPES = [
        ('checking', 'Текущий счет'),
        ('savings', 'Сберегательный счет'),
        ('credit', 'Кредитный счет'),
    ]

    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='accounts')
    account_number = models.CharField(max_length=20, unique=True, help_text='Уникальный номер счета')
    account_type = models.CharField(max_length=20, choices=ACCOUNT_TYPES)
    balance = models.DecimalField(max_digits=15, decimal_places=2, default=0.00)
    is_active = models.BooleanField(default=True)
    opened_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.account_number} ({self.get_account_type_display()})'
    
    class Meta:
        verbose_name = 'Счет'
        verbose_name_plural = 'Счета'
    