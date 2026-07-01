from decimal import Decimal

def calculate_landed_cost(cfr_value_usd, exchange_rate, cd_percent=25, rd_percent=3, sd_percent=0, vat_percent=15, ait_percent=5, at_percent=5):
    """
    Calculates the Total Landed Cost based on NBR Customs Duty structure.
    """
    assessable_value = cfr_value_usd * exchange_rate
    
    cd_amount = assessable_value * (Decimal(cd_percent) / 100)
    rd_amount = assessable_value * (Decimal(rd_percent) / 100)
    
    # SD is calculated on (AV + CD + RD)
    sd_base = assessable_value + cd_amount + rd_amount
    sd_amount = sd_base * (Decimal(sd_percent) / 100)
    
    # VAT is calculated on (AV + CD + RD + SD)
    vat_base = sd_base + sd_amount
    vat_amount = vat_base * (Decimal(vat_percent) / 100)
    
    # AIT is calculated on AV
    ait_amount = assessable_value * (Decimal(ait_percent) / 100)
    
    # AT is calculated on (AV + CD + RD + SD)
    at_amount = vat_base * (Decimal(at_percent) / 100)
    
    total_duty = cd_amount + rd_amount + sd_amount + vat_amount + ait_amount + at_amount
    total_landed_cost = assessable_value + total_duty
    
    return {
        "assessable_value": assessable_value,
        "duties": {
            "CD": cd_amount,
            "RD": rd_amount,
            "SD": sd_amount,
            "VAT": vat_amount,
            "AIT": ait_amount,
            "AT": at_amount
        },
        "total_duty": total_duty,
        "total_landed_cost": total_landed_cost
    }

def calculate_mushak_6_3(unit_price, quantity, vat_percent=15, sd_percent=0):
    """
    Calculates the breakdown for a Mushak 6.3 Tax Invoice.
    """
    taxable_value = Decimal(unit_price) * Decimal(quantity)
    sd_amount = taxable_value * (Decimal(sd_percent) / 100)
    vat_amount = (taxable_value + sd_amount) * (Decimal(vat_percent) / 100)
    grand_total = taxable_value + sd_amount + vat_amount
    
    return {
        "taxable_value": taxable_value,
        "sd_amount": sd_amount,
        "vat_amount": vat_amount,
        "grand_total": grand_total
    }

def calculate_cash_summary(transactions):
    """
    Summarizes money inflow and outflow.
    transactions: list of dicts {'type': 'IN'/'OUT', 'amount': Decimal, 'category': str}
    """
    inflow = sum(t['amount'] for t in transactions if t['type'] == 'IN')
    outflow = sum(t['amount'] for t in transactions if t['type'] == 'OUT')
    net_cash_flow = inflow - outflow
    
    return {
        "total_inflow": inflow,
        "total_outflow": outflow,
        "net_cash_flow": net_cash_flow
    }

def get_receivables_aging(invoices):
    """
    Groups outstanding bills by age.
    invoices: list of dicts {'id': int, 'amount': Decimal, 'days_overdue': int}
    """
    aging = {
        "0-30_days": Decimal("0.00"),
        "31-60_days": Decimal("0.00"),
        "60+_days": Decimal("0.00")
    }
    
    for inv in invoices:
        if inv['days_overdue'] <= 30:
            aging["0-30_days"] += inv['amount']
        elif inv['days_overdue'] <= 60:
            aging["31-60_days"] += inv['amount']
        else:
            aging["60+_days"] += inv['amount']
            
    return aging

from fpdf import FPDF

class MushakPDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, 'Government of the People\'s Republic of Bangladesh', 0, 1, 'C')
        self.set_font('Arial', '', 10)
        self.cell(0, 5, 'National Board of Revenue', 0, 1, 'C')
        self.set_font('Arial', 'B', 14)
        self.cell(0, 10, 'Tax Invoice (Mushak 6.3)', 0, 1, 'C')
        self.ln(5)

def generate_pdf_invoice(sale_data, items, business_info=None):
    pdf = MushakPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=10)
    
    # Business Identity Header
    if business_info:
        pdf.set_font('Arial', 'B', 16)
        pdf.cell(0, 10, business_info.get('name', 'DeshiStack Business'), 0, 1, 'C')
        pdf.set_font('Arial', '', 9)
        pdf.cell(0, 5, f"BIN: {business_info.get('bin', 'N/A')} | TIN: {business_info.get('tin', 'N/A')}", 0, 1, 'C')
        pdf.cell(0, 5, business_info.get('address', ''), 0, 1, 'C')
        pdf.ln(10)

    pdf.set_font("Arial", size=10)
    # Invoice Info
    pdf.cell(100, 10, f"Customer: {sale_data.get('customer', 'Walking Customer')}")
    pdf.cell(0, 10, f"Date: {sale_data.get('date', 'N/A')}", ln=1, align='R')
    pdf.ln(5)
    
    # Table Header
    pdf.set_fill_color(200, 220, 255)
    pdf.cell(80, 10, "Product Name", 1, 0, 'C', 1)
    pdf.cell(30, 10, "Qty", 1, 0, 'C', 1)
    pdf.cell(40, 10, "Unit Price", 1, 0, 'C', 1)
    pdf.cell(40, 10, "VAT (15%)", 1, 1, 'C', 1)
    
    # Items
    for item in items:
        pdf.cell(80, 10, item['name'], 1)
        pdf.cell(30, 10, str(item['qty']), 1, 0, 'C')
        pdf.cell(40, 10, f"{item['price']:,.2f}", 1, 0, 'R')
        pdf.cell(40, 10, f"{item['vat']:,.2f}", 1, 1, 'R')
        
    pdf.ln(10)
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(150, 10, "Grand Total (Inc. VAT):", 0, 0, 'R')
    pdf.cell(0, 10, f"BDT {sale_data['grand_total']:,.2f}", 0, 1, 'R')
    
    return pdf.output(dest='S').encode('latin-1')

def calculate_festival_bonus(basic_salary, tenure_months):
    """
    Estimates Festival Bonus based on tenure (Bangladesh Labor Act guidelines).
    """
    if tenure_months < 6:
        return Decimal("0.00")  # Usually requires 6 months for full bonus
    elif tenure_months < 12:
        return Decimal(basic_salary) * Decimal("0.5")  # Half basic
    else:
        return Decimal(basic_salary)  # Full basic bonus

def get_low_stock_items(products, threshold=5):
    """
    Identifies products with stock below the safety threshold.
    """
    return [p for p in products if p.get('stock', 0) <= threshold]

def get_top_selling_products(sales):
    """
    Ranks products by total quantity sold.
    """
    product_counts = {}
    for sale in sales:
        for item in sale.get('items', []):
            name = item['name']
            product_counts[name] = product_counts.get(name, 0) + item['qty']
    
    # Sort and return top 5
    sorted_products = sorted(product_counts.items(), key=lambda x: x[1], reverse=True)
    return sorted_products[:5]

def get_service_status_color(status):
    """
    Returns a color code for the service status.
    """
    colors = {
        "Pending": "var(--color-status-warning-text)",
        "In Progress": "var(--color-viz-1-ink)",
        "Ready": "var(--color-status-success-text)",
        "Delivered": "var(--color-text-secondary)"
    }
    return colors.get(status, "var(--color-text-primary)")

import shutil
def create_backup(source_file):
    """
    Creates a timestamped backup of the database file.
    """
    try:
        backup_file = source_file.replace('.json', '_backup.json')
        shutil.copy2(source_file, backup_file)
        return True
    except:
        return False

import hashlib

def hash_password(password):
    """Simple secure hashing for passwords."""
    return hashlib.sha256(password.encode()).hexdigest()

def verify_password(stored_hash, input_password):
    return stored_hash == hashlib.sha256(input_password.encode()).hexdigest()

import os
import json
def get_global_metrics(user_list):
    """
    Scans all user data files to aggregate platform-wide stats.
    """
    total_revenue = 0
    total_sales_count = 0
    
    for username in user_list:
        path = f"data_{username}.json"
        if os.path.exists(path):
            with open(path, "r") as f:
                data = json.load(f)
                total_sales_count += len(data.get("sales", []))
                for sale in data.get("sales", []):
                    total_revenue += sale.get("grand_total", 0)
    
    return {
        "total_users": len(user_list),
        "global_revenue": total_revenue,
        "total_sales_count": total_sales_count
    }
