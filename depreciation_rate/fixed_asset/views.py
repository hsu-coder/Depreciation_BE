from django.shortcuts import render
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from django.shortcuts import get_object_or_404
from .models import (
    Company, Department, CompanyDepartment, WorkInProcess, WipItem, GeneralLedger, Register, AccessoriesGroup, Account, Depreciation, AdditionalCost
)
from .serializers import (
    CompanySerializer, DepartmentSerializer, CompanyDepartmentSerializer, WorkInProcessSerializer, WipItemSerializer, GeneralLedgerSerializer, RegisterSerializer, AccessoriesGroupSerializer, AccountSerializer, DepreciationSerializer, AdditionalCostSerializer
)

class CompanyViewSet(viewsets.ModelViewSet):
    queryset = Company.objects.all()
    serializer_class = CompanySerializer

class DepartmentViewSet(viewsets.ModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer

class CompanyDepartmentViewSet(viewsets.ModelViewSet):
    queryset = CompanyDepartment.objects.select_related('company', 'dept').all()
    serializer_class = CompanyDepartmentSerializer

class AccessoriesGroupViewSet(viewsets.ModelViewSet):
    queryset = AccessoriesGroup.objects.all()
    serializer_class = AccessoriesGroupSerializer

class WorkInProcessViewSet(viewsets.ModelViewSet):
    queryset = WorkInProcess.objects.select_related('company', 'dept').all()
    serializer_class = WorkInProcessSerializer

    @action(detail=True, methods=['get'])
    def items(self, request, pk=None):
        wip = self.get_object()
        items = WipItem.objects.filter(wip=wip)
        serializer = WipItemSerializer(items, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def add_item(self, request, pk=None):
        wip = self.get_object()
        data = request.data.copy()
        data['wip'] = wip.id
        serializer = WipItemSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=True, methods=['post'])
    def complete(self, request, pk=None):
        wip = self.get_object()
        wip.status = 'Completed'
        wip.save()

        gl_entry = GeneralLedger.objects.create(
            ref_type='WIP',
            wip=wip,
            gl_date=wip.end_date or wip.start_date,
            description=f"WIP completed for {wip.project_name}",
            account_type='Asset Transfer',
            debit_account=wip.total_amount,
            credit_account=0.0,
            amount=wip.total_amount

        )
        return Response({
            'message':'Wip marked as Completed and GL entry created.',
            'gl_id':gl_entry.gl_id
        })

class WipItemViewSet(viewsets.ModelViewSet):
    queryset = WipItem.objects.all()
    serializer_class = WipItemSerializer

class AccountViewSet(viewsets.ModelViewSet):
    queryset = Account.objects.select_related('company', 'dept').all()
    serializer_class = AccountSerializer
    
class GeneralLedgerViewSet(viewsets.ModelViewSet):
    queryset = GeneralLedger.objects.select_related('wip', 'register').all()
    serializer_class = GeneralLedgerSerializer

class RegisterViewSet(viewsets.ModelViewSet):
    queryset = Register.objects.select_related('company', 'dept','account', 'accessory','wip').all()
    serializer_class = RegisterSerializer

    @action(detail=True, methods=['post'])
    def add_additional_cost(self, request, pk=None):
        register = self.get_object()
        data = request.data.copy()
        data['register'] = register.id
        serializer = AdditionalCostSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class DepreciationViewSet(viewsets.ModelViewSet):
    queryset = Depreciation.objects.select_related('company', 'register','account').all()
    serializer_class = DepreciationSerializer


class AdditionalCostViewSet(viewsets.ModelViewSet):
    queryset = AdditionalCost.objects.select_related('register').all()
    serializer_class = AdditionalCostSerializer
