from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    StaffViewSet,
    FeeStructureViewSet,
    PaymentViewSet,
    SalaryViewSet,
    ProfessorSalaryViewSet,
)

router = DefaultRouter()
router.register(r'staff', StaffViewSet, basename='staff')
router.register(r'fee-structure', FeeStructureViewSet, basename='fee-structure')
router.register(r'payments', PaymentViewSet, basename='payments')
router.register(r'salaries', SalaryViewSet, basename='salaries')
router.register(r'professor-salary', ProfessorSalaryViewSet, basename='professor-salary')

urlpatterns = [
    path('api/admin_api/', include(router.urls)),
]
