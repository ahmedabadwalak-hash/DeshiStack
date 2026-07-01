# 🇧🇩 DeshiStack: The Bangladeshi-First Business Suite

**DeshiStack** is a comprehensive, modular ERP and Business Operating System specifically designed to comply with Bangladeshi government regulations, NBR VAT rules, and local business practices.

## 🚀 Key Features
- **NBR VAT Compliance:** Automated generation of Mushak 6.3 (Tax Invoice) and 9.1 (Monthly Returns).
- **Import/Export Management:** Advanced Landed Cost calculator including CD, RD, SD, VAT, AIT, and AT (Finance Ordinance 2025).
- **Treasury & Cash Flow:** Track money inflow/outflow, customer advances, and automated aging reports for 'Baki' (Receivables).
- **Mobile-First PWA:** Works as a web software and can be installed as an app on Android and iOS.
- **Bilingual Support:** Designed for English and Bengali business terminology.

## 🛠 Tech Stack
- **Backend/Logic:** Python 3.11+
- **Frontend:** Streamlit (Web) & Flutter-ready API architecture.
- **Data:** JSON-based persistence (Scalable to PostgreSQL).

## 📦 Installation & Deployment
1. **Local Run:**
   ```bash
   pip install -r requirements.txt
   streamlit run webapp.py
   ```
2. **Internet Deployment:**
   - Upload all files to a GitHub repository.
   - Connect the repository to **Streamlit Cloud**.
   - Set `webapp.py` as the main entry point.

## 🔒 Security
- Default login: `admin` / `deshi123`
- Role-based access control ready.

---
*Built for the resilient businesses of Bangladesh.*
