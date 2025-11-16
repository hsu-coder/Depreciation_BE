from rest_framework import serializers
from .models import (
    Company, Department, CompanyDepartment, WorkInProcess, WipItem, AccessoriesGroup, GeneralLedger, Register, Depreciation, Account, AdditionalCost
)

class CompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = Company
        fields = "__all__"


class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = "__all__"


class CompanyDepartmentSerializer(serializers.ModelSerializer):
    company = CompanySerializer(read_only=True)
    dept= DepartmentSerializer(read_only=True)

    class Meta:
        model = CompanyDepartment
        fields = "__all__"

class AccessoriesGroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = AccessoriesGroup
        fields = "__all__"

class WipItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = WipItem
        fields = "__all__"

class WorkInProcessSerializer(serializers.ModelSerializer):
    company = CompanySerializer(read_only=True)
    dept = DepartmentSerializer(read_only=True)
    wip_items = WipItemSerializer(source='wipitem_set', many=True, read_only=True)

    class Meta:
        model = WorkInProcess
        fields = "__all__"

class AccountSerializer(serializers.ModelSerializer):
    company = CompanySerializer(read_only=True)
    dept = DepartmentSerializer(read_only=True)

    class Meta:
        model = Account
        fields = "__all__"

class GeneralLedgerSerializer(serializers.ModelSerializer):
    wip = WorkInProcessSerializer(read_only=True)
    register = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = GeneralLedger
        fields = "__all__"


class RegisterSerializer(serializers.ModelSerializer):
    company = CompanySerializer(read_only=True)
    dept = DepartmentSerializer(read_only=True)
    account = AccountSerializer(read_only=True)
    accessory = AccessoriesGroupSerializer(read_only=True)
    wip = WorkInProcessSerializer(read_only=True)

    class Meta:
        model = Register
        fields = "__all__"


class DepreciationSerializer(serializers.ModelSerializer):
    company = CompanySerializer(read_only=True)
    register = RegisterSerializer(read_only=True)
    account = AccountSerializer(read_only=True)

    class Meta:
        model = Depreciation
        fields = "__all__"


class AdditionalCostSerializer(serializers.ModelSerializer):
    register = RegisterSerializer(read_only=True)

    class Meta:
        model = AdditionalCost
        fields = "__all__"


