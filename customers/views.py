from rest_framework import viewsets
# Временный доступ без аутентификации (в продакшене поменять на IsAuthenticated)
from rest_framework.permissions import AllowAny
from .models import Customer
from .serializers import CustomerSerializer



class CustomerViewSet(viewsets.ModelViewSet):
    queryset = Customer.objects.prefetch_related('accounts').all()
    serializer_class = CustomerSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return Customer.objects.prefetch_related('accounts')