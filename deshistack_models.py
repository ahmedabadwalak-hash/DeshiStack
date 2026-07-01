from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal

class Category(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=255)
    sku = models.CharField(max_length=100, unique=True)
    hs_code = models.CharField(max_length=20, help_text="Harmonized System Code for NBR tracking")
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True)
    unit_price = models.DecimalField(max_digits=12, decimal_places=2)
    vat_rate = models.DecimalField(max_digits=5, decimal_places=2, default=15.00, help_text="Standard VAT rate in Bangladesh is 15%")
    sd_rate = models.DecimalField(max_digits=5, decimal_places=2, default=0.00, help_text="Supplementary Duty rate if applicable")
    stock_quantity = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.name} ({self.sku})"

class Supplier(models.Model):
    name = models.CharField(max_length=255)
    bin_number = models.CharField(max_length=20, help_text="13-digit Business Identification Number (BIN)")
    address = models.TextField()
    contact_person = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)

class Customer(models.Model):
    name = models.CharField(max_length=255)
    bin_number = models.CharField(max_length=20, blank=True, null=True)
    phone = models.CharField(max_length=15)
    email = models.EmailField(blank=True)
    total_receivable = models.DecimalField(max_digits=15, decimal_places=2, default=0.00)

class Transaction(models.Model):
    TRANSACTION_TYPES = [('IN', 'Inflow'), ('OUT', 'Outflow')]
    type = models.CharField(max_length=3, choices=TRANSACTION_TYPES)
    amount = models.DecimalField(max_digits=15, decimal_places=2)
    date = models.DateTimeField(auto_now_add=True)
    category = models.CharField(max_length=100, help_text="e.g. Sales, Rent, Utility, Salary")
    reference = models.CharField(max_length=100, blank=True, help_text="Invoice or Bill number")

class AdvancePayment(models.Model):
    ENTITY_TYPES = [('CUST', 'Customer'), ('SUPP', 'Supplier')]
    entity_type = models.CharField(max_length=4, choices=ENTITY_TYPES)
    entity_id = models.IntegerField()
    amount = models.DecimalField(max_digits=15, decimal_places=2)
    date = models.DateField()
    purpose = models.TextField(blank=True)

class LCRecord(models.Model):
    lc_number = models.CharField(max_length=100, unique=True)
    bank_name = models.CharField(max_length=255)
    opening_date = models.DateField()
    amount_currency = models.DecimalField(max_digits=15, decimal_places=2)
    currency = models.CharField(max_length=3, default="USD")
    exchange_rate = models.DecimalField(max_digits=10, decimal_places=4)
    
    # Duty Components (NBR 2025-26)
    cd_amount = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    rd_amount = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    sd_amount = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    vat_amount = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    ait_amount = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    at_amount = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    
    other_charges = models.DecimalField(max_digits=15, decimal_places=2, default=0, help_text="Bank/C&F/Insurance")

    def get_landed_cost_total(self):
        return (self.amount_currency * self.exchange_rate) + self.cd_amount + self.rd_amount + self.sd_amount + self.vat_amount + self.ait_amount + self.at_amount + self.other_charges

class Purchase(models.Model):
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE)
    challan_number = models.CharField(max_length=50, help_text="Mushak 6.1 Purchase Challan Number")
    purchase_date = models.DateField()
    total_amount = models.DecimalField(max_digits=15, decimal_places=2)
    vat_amount = models.DecimalField(max_digits=15, decimal_places=2)
    is_vds_applicable = models.BooleanField(default=False)
    vds_amount = models.DecimalField(max_digits=15, decimal_places=2, default=0.00)

class Sale(models.Model):
    customer_name = models.CharField(max_length=255, blank=True, null=True)
    customer_bin = models.CharField(max_length=20, blank=True, null=True)
    sale_date = models.DateTimeField(auto_now_add=True)
    total_taxable_value = models.DecimalField(max_digits=15, decimal_places=2)
    total_vat = models.DecimalField(max_digits=15, decimal_places=2)
    total_sd = models.DecimalField(max_digits=15, decimal_places=2, default=0.00)
    grand_total = models.DecimalField(max_digits=15, decimal_places=2)

    def generate_mushak_6_3(self):
        """Logic to generate NBR Mushak 6.3 Tax Invoice"""
        pass

class SaleItem(models.Model):
    sale = models.ForeignKey(Sale, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    unit_price = models.DecimalField(max_digits=12, decimal_places=2)
    vat_percent = models.DecimalField(max_digits=5, decimal_places=2)
    sd_percent = models.DecimalField(max_digits=5, decimal_places=2, default=0.00)
    line_total = models.DecimalField(max_digits=15, decimal_places=2)

class MushakReturn(models.Model):
    REPORT_MONTHS = [(i, i) for i in range(1, 13)]
    month = models.IntegerField(choices=REPORT_MONTHS)
    year = models.IntegerField()
    total_output_tax = models.DecimalField(max_digits=18, decimal_places=2)
    total_input_tax = models.DecimalField(max_digits=18, decimal_places=2)
    net_tax_payable = models.DecimalField(max_digits=18, decimal_places=2)
    submission_date = models.DateField(null=True, blank=True)
    is_submitted = models.BooleanField(default=False)
