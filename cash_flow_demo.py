from deshistack_logic import calculate_cash_summary, get_receivables_aging
from decimal import Decimal

print("--- DeshiStack: Treasury & Cash Flow Dashboard Demo ---")

# 1. Simulate Transactions
transactions = [
    {'type': 'IN', 'amount': Decimal('50000'), 'category': 'Product Sale'},
    {'type': 'IN', 'amount': Decimal('15000'), 'category': 'Advance from Customer'},
    {'type': 'OUT', 'amount': Decimal('35000'), 'category': 'Import Duty Payment'},
    {'type': 'OUT', 'amount': Decimal('5000'), 'category': 'Office Rent'},
    {'type': 'OUT', 'amount': Decimal('12000'), 'category': 'Advance to Supplier'}
]

cash_summary = calculate_cash_summary(transactions)

print("\n[1] CASH FLOW SUMMARY")
print(f"Total Money In:  ৳ {cash_summary['total_inflow']:,.2f}")
print(f"Total Money Out: ৳ {cash_summary['total_outflow']:,.2f}")
print(f"Net Cash Flow:   ৳ {cash_summary['net_cash_flow']:,.2f}")

# 2. Simulate Receivables (Baki)
print("\n[2] BILLS RECEIVABLE (AGING REPORT)")
outstanding_invoices = [
    {'id': 101, 'amount': Decimal('12000'), 'days_overdue': 15},
    {'id': 102, 'amount': Decimal('8500'), 'days_overdue': 45},
    {'id': 103, 'amount': Decimal('25000'), 'days_overdue': 75},
    {'id': 104, 'amount': Decimal('5000'), 'days_overdue': 5}
]

aging_report = get_receivables_aging(outstanding_invoices)

print(f"0 - 30 Days:  ৳ {aging_report['0-30_days']:,.2f} (Safe)")
print(f"31 - 60 Days: ৳ {aging_report['31-60_days']:,.2f} (Follow-up needed)")
print(f"60+ Days:     ৳ {aging_report['60+_days']:,.2f} (CRITICAL: Risk of Bad Debt)")

print("\n--- Treasury Management Logic Verified ---")
