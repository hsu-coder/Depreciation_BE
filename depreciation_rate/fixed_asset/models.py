from django.db import models

class Company(models.Model):
    company_id = models.AutoField(primary_key=True)
    company_name = models.CharField(max_length=255)
    company_name_short = models.CharField(max_length=100, blank=True, null=True)
    branch = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        db_table = "company"

    def __str__(self):
        return self.company_name



class Department(models.Model):
    dept_id = models.AutoField(primary_key=True)
    dept_code = models.CharField(max_length=50)
    dept_name = models.CharField(max_length=255)

    class Meta:
        db_table = "department"

    def __str__(self):
        return self.dept_name


class CompanyDepartment(models.Model):
    company_dept_id = models.AutoField(primary_key=True)
    company = models.ForeignKey(Company, on_delete=models.CASCADE)
    dept = models.ForeignKey(Department, on_delete=models.CASCADE)

    class Meta:
        db_table = "company_department"

    def __str__(self):
        return f"{self.company.company_name} - {self.department.dept_name}"

class AccessoriesGroup(models.Model):
    accessory_id = models.AutoField(primary_key=True)
    accessory_code = models.CharField(max_length=50)
    accessory_name = models.CharField(max_length=255)

    class Meta:
        db_table = "accessories_group"

    def __str__(self):
        return f"{self.accessory_code} - {self.accessory_name}"


class WorkInProcess(models.Model):
    STATUS_CHOICES = [
        ('In Progress', 'In Progress'),
        ('Completed', 'Completed'),
    ]
    wip_id = models.AutoField(primary_key=True)
    project_name = models.CharField(max_length=255)
    company = models.ForeignKey(Company, on_delete=models.CASCADE)
    dept = models.ForeignKey(Department, on_delete=models.CASCADE)
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    description = models.CharField(max_length=255)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='In Progress')
    total_amount = models.FloatField(default=0.0)

    class Meta:
        db_table = "work_in_process"


    def __str__(self):
        return f"{self.project_name}({self.status})"


class WipItem(models.Model):
    item_id = models.AutoField(primary_key=True)
    wip = models.ForeignKey(WorkInProcess, on_delete=models.CASCADE)
    item_name = models.CharField(max_length=255)
    quantity = models.FloatField(default=0.0)
    unit_cost = models.FloatField(default=0.0)
    total_cost = models.FloatField(default=0.0)

    class Meta:
        db_table = "wip_items"

    def save (self, *args, **kwargs):
        self.total_cost = self.quantity * self. unit_cost
        super().save(*args,**kwargs)

    def __str__(self):
        return f"{self.item_name} (*{self.quantity})"





class Account(models.Model):
    account_id = models.AutoField(primary_key=True)
    company = models.ForeignKey(Company, on_delete=models.CASCADE)
    dept = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True)
    account_code = models.CharField(max_length=50)
    account_name = models.CharField(max_length=255)
    account_type = models.CharField(max_length=100)
    currency = models.CharField(max_length=10)

    class Meta:
        db_table = "account"

    def __str__(self):
        return f"{self.account_code} - {self.account_name}"


class Register(models.Model):
    register_id = models.AutoField(primary_key=True)
    company = models.ForeignKey(Company, on_delete=models.CASCADE)
    account = models.ForeignKey(Account, on_delete=models.SET_NULL, null=True, blank=True)
    dept = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True)
    accessory = models.ForeignKey(AccessoriesGroup, on_delete=models.SET_NULL, null=True, blank=True)
    wip = models.ForeignKey(WorkInProcess, on_delete=models.SET_NULL, null=True, blank=True)
    fixed_asset_code = models.CharField(max_length=100)
    acquisition_date = models.DateField()
    auto_increment = models.BooleanField(default=False)
    description = models.CharField(max_length=255, blank=True, null=True)
    asset_name = models.CharField(max_length=255)
    asset_model = models.CharField(max_length=255, blank=True, null=True)
    asset_group = models.CharField(max_length=255, blank=True, null=True)
    useful_life = models.IntegerField()
    currency = models.CharField(max_length=10)
    original_cost = models.FloatField()
    residual = models.FloatField(default=0.0)
    transportation_fee = models.FloatField(default=0.0)
    tax = models.FloatField(default=0.0)
    other_fee = models.FloatField(default=0.0)
    total_amount = models.FloatField(default=0.0)
    addition_amount = models.FloatField(default=0.0)

    class Meta:
        db_table = "register"


    def __str__(self):
        return f"{self.asset_name} ({self.fixed_asset_code})"


class GeneralLedger(models.Model):
    REF_TYPE_CHOICES = [
        ('WIP', 'Work In Process'),
        ('REGISTER', 'Register'),
    ]

    gl_id = models.AutoField(primary_key=True)
    ref_type = models.CharField(max_length=20, choices=REF_TYPE_CHOICES)
    wip = models.ForeignKey(WorkInProcess, on_delete=models.CASCADE, null=True, blank=True)
    register = models.ForeignKey(Register, on_delete=models.CASCADE, null=True, blank=True)
    gl_date = models.DateField()
    description = models.CharField(max_length=255, blank=True, null=True)
    account_type = models.CharField(max_length=255)
    debit_account = models.FloatField(default=0.0)
    credit_account = models.FloatField(default=0.0)    
    amount = models.FloatField(default=0.0)

    class Meta:
        db_table = "general_ledger"

    def __str__(self):
        return f"{self.ref_type} - {self.amount} Ks"

class Depreciation(models.Model):
    METHOD_CHOICES = [
        ('Straight Line', 'Straight Line'),
        ('Declining Balance', 'Declining Balance'),
        ('Sum of Years Digits', 'Sum of Years Digits'),
    ]

    COMPUTATION_CHOICES = [
        ('DAILY', 'Daily'),
        ('MONTHLY', 'Monthly'),
        ('YEARLY', 'Yearly'),
    ]

    depreciation_id = models.AutoField(primary_key=True)
    company = models.ForeignKey(Company, on_delete=models.CASCADE)
    register = models.ForeignKey(Register, on_delete=models.CASCADE)
    account = models.ForeignKey(Account, on_delete=models.SET_NULL, null=True, blank=True)
    depreciation_date = models.DateField()
    method = models.CharField(max_length=50, choices=METHOD_CHOICES)
    computation = models.CharField(max_length=50, choices=COMPUTATION_CHOICES)
    book_value = models.FloatField(default=0.0)
    depreciation_account = models.CharField(max_length=255)
    expense_account = models.CharField(max_length=255)
    journal = models.CharField(max_length=255, blank=True, null=True)
    depreciation_rate = models.FloatField(default=0.0)
    accumulated_depreciation = models.FloatField(default=0.0)

    class Meta:
        db_table = "depreciation"

    def __str__(self):
        return f"{self.register.asset_name} - {self.method}"


class AdditionalCost(models.Model):
    additional_cost_id = models.AutoField(primary_key=True)
    register = models.ForeignKey(Register, on_delete=models.CASCADE)
    cost = models.FloatField(default=0.0)
    additional_cost_date = models.DateField()
    total_amount = models.FloatField(default=0.0)

    class Meta:
        db_table = "additional_cost"

    def __str__(self):
        return f"Additional cost for {self.register.asset_name}"