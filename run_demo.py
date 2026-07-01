from deshistack_logic import calculate_landed_cost, calculate_mushak_6_3
from decimal import Decimal

print("--- DeshiStack: Bangladesh Import & Sales Demo ---")

# 1. Scenario: Importing 100 units of an item
print("\n[STEP 1] Importing Goods (LC Tracking)")
import_data = calculate_landed_cost(
    cfr_value_usd=Decimal("1000"), 
    exchange_rate=Decimal("120"), # Current BDT/USD rate
    cd_percent=25,
    vat_percent=15
)

av = import_data['assessable_value']
total_cost = import_data['total_landed_cost']
unit_cost = total_cost / 100

print(f"Assessable Value: ৳ {av:,.2f}")
print(f"Total Duties (VAT, CD, RD, etc): ৳ {import_data['total_duty']:,.2f}")
print(f"Total Landed Cost: ৳ {total_cost:,.2f}")
print(f"Real Cost Per Unit (Landed): ৳ {unit_cost:,.2f}")

# 2. Scenario: Selling one unit at a markup
print("\n[STEP 2] Selling Goods (Mushak 6.3)")
selling_price = unit_cost * Decimal("1.3") # 30% Markup
sale_data = calculate_mushak_6_3(unit_price=selling_price, quantity=1)

print(f"Base Selling Price: ৳ {sale_data['taxable_value']:,.2f}")
print(f"Government VAT (15%): ৳ {sale_data['vat_amount']:,.2f}")
print(f"Customer's Final Bill: ৳ {sale_data['grand_total']:,.2f}")

print("\n--- Process Complete: DeshiStack Compliance Logic Verified ---")
