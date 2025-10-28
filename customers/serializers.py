from rest_framework import serializers
from .models import Customer, Account



# Сериализатор для модели Account
class AccountSerializer(serializers.ModelSerializer):
    class Meta:
        model = Account
        fields = ['id', 'account_number', 'account_type', 'balance', 'is_active', 'opened_at']
        read_only_fields = ['opened_at']


# Сериализатор для модели Customer
class CustomerSerializer(serializers.ModelSerializer):
    accounts = AccountSerializer(many=True, read_only=True)

    class Meta:
        model = Customer
        fields = ['id', 'inn', 'full_name', 'email', 'phone', 'created_at', 'accounts']
        read_only_fields = ['created_at']