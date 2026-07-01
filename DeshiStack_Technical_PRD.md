# Technical PRD: DeshiStack (The Bangladeshi-First ERP)

## 1. Project Overview
**DeshiStack** is an all-in-one business management platform built specifically for the Bangladeshi market. Its core differentiator is built-in compliance with the National Board of Revenue (NBR), Bangladesh Labor Act 2006, and local banking standards.

### 1.1 Objectives
- **Compliance by Default:** Eliminate the need for third-party localization modules.
- **Scalability:** Transition seamlessly from a single-user mobile app (Basic) to a multi-conglomerate system (Enterprise).
- **Accessibility:** Support Bengali language and low-bandwidth/offline scenarios.

---

## 2. Core Compliance Modules

### 2.1 VAT Management (NBR iVAS Compliance)
- **Automatic Registering:** Automatically populate Mushak 6.1 (Purchase) and 6.2 (Sales) books based on transactions.
- **Mushak 6.3 Generation:** Real-time generation of tax invoices at the point of sale.
- **VAT Return (Mushak 9.1):** One-click generation of the monthly VAT return file, ready for manual or API upload to NBR.
- **VDS Certificates:** Automatic tracking of VAT Deducted at Source and certificate generation.

### 2.2 HR & Payroll (Labor Act 2006)
- **Festival Bonus:** Automatic calculation based on 2 annual festivals (typically Eid-ul-Fitr and Eid-ul-Adha) and employee tenure.
- **WPPF:** Workers' Profit Participation Fund calculation (5% of net profit allocation).
- **Leave Management:** Standard 14-day Casual, 10-day Sick, and Earned Leave logic.

### 2.3 Import/Export (Customs)
- **LC Tracking:** Manage Letter of Credit stages (Opening, Amendment, Maturity).
- **Landed Cost:** Calculate the true cost of inventory by factoring in CD, RD, SD, and AIT from Bill of Entry (Compliance with Finance Ordinance 2025).

### 2.4 Treasury & Cash Flow
- **Money Inflow/Outflow:** Categorized tracking of all cash/bank movements.
- **Advances:** Dedicated ledger for Customer pre-payments and Supplier deposits.
- **Bills Receivable:** Automated aging reports for outstanding customer invoices.

---

## 3. Modular Architecture

### 3.1 Basic Tier (SME)
- Mobile-first POS.
- Simple Stock management.
- Digital 'Baki' (Credit) Khata.
- SMS/WhatsApp alerts for customers.

### 3.2 Professional Tier (Growing Businesses)
- Multi-user access with roles.
- Double-entry accounting.
- Automated Payroll & BEFTN bank file generation.

### 3.3 Enterprise Tier (Conglomerates)
- Multi-company/Parent-subsidiary setup.
- MRP (Manufacturing Resource Planning).
- Deep API integrations for third-party logistics (Pathao, Paperfly).

---

## 4. Multi-Platform Architecture

DeshiStack is designed as a **Hybrid Cloud System**, allowing it to run as both a lightweight Mobile App and a comprehensive Web Software.

### 4.1 Web Software (Internet Software)
- **Role:** Comprehensive Administration, Detailed Reporting, and Group Management.
- **Tech:** React.js / Next.js.
- **Access:** Accessible via any browser (app.deshistack.com.bd).
- **Features:** Detailed audit logs, bulk data import/export, NBR return filing, and HR management.

### 4.2 Mobile App (Android/iOS)
- **Role:** Point of Sale (POS), Field Sales, and Real-time Monitoring.
- **Tech:** Flutter (Single codebase for Android and iOS).
- **Offline Mode:** Uses a local SQLite database for transactions when the internet is unavailable; auto-syncs to the cloud once connected.
- **Features:** Barcode scanning via camera, Mushak 6.3 SMS receipts, and 'Baki' reminders.

## 5. Technical Stack

| Layer | Technology |
| :--- | :--- |
| **Backend API** | Python 3.11 / Django REST Framework |
| **Database** | PostgreSQL (Cloud) / SQLite (Mobile Offline) |
| **Web Frontend** | Next.js (Tailwind CSS) |
| **Mobile App** | Flutter |
| **Auth** | JWT (JSON Web Tokens) for secure cross-platform login |

---

## 5. Security & Data Sovereignty
- **Data Residency:** Hosted within Bangladeshi territory (e.g., Tier-IV Data Centers in Kaliakair or private local clouds) to satisfy government data sovereignty requirements.
- **Encryption:** AES-256 for financial records; 2FA (SMS-based) for all staff logins.

---

## 6. Implementation Roadmap

### Phase 1: MVP (Months 1-3)
- Core Accounting + Mushak 6.3 + SME Mobile App.
### Phase 2: Growth (Months 4-6)
- HR/Payroll + Mushak 9.1 + Professional Web Dashboard.
### Phase 3: Enterprise (Months 7-12)
- Manufacturing + LC/Customs + Full API Gateway.
