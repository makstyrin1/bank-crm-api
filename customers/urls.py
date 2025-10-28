from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CustomerViewSet



router = DefaultRouter()

# Регистрируем CustomerViewSet по 'customers' api/customers/
router.register(r'customers', CustomerViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
]