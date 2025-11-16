from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import(
    CompanyViewSet, DepartmentViewSet, CompanyDepartmentViewSet, AccessoriesGroupViewSet, WipItemViewSet, WorkInProcessViewSet, GeneralLedgerViewSet, RegisterViewSet, AccountViewSet, DepreciationViewSet, AdditionalCostViewSet
)

router = DefaultRouter()
router.register('companies', CompanyViewSet)
router.register('departments', DepartmentViewSet)
router.register('companydept', CompanyDepartmentViewSet)
router.register('accessories', AccessoriesGroupViewSet)
router.register('work_in_processes', WorkInProcessViewSet)
router.register('wip_items', WipItemViewSet)
router.register('general_ledgers', GeneralLedgerViewSet)
router.register('registers', RegisterViewSet)
router.register('accounts', AccountViewSet)
router.register('depreciations', DepreciationViewSet)
router.register('additional_costs', AdditionalCostViewSet)

urlpatterns = [
    path('', include(router.urls)),
]