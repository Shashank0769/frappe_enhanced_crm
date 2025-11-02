# 🧩 Enhanced CRM - Frappe App

## 📘 Overview
**Enhanced CRM** is a custom Frappe app built to extend the default CRM module.  
It securely captures, validates, verifies, and maps critical financial identifiers such as **BOID**, **PAN**, and **Bank Details** across the workflow — from **Lead → Customer → Sales Order**.

This app demonstrates custom DocType creation, client-server scripting, API simulation, and data mapping using the Frappe framework.

---

## 🏗️ Key Features

### 🔹 1. Custom App & Module
- Created a new Frappe app: `enhanced_crm`
- Defined a new module **Enhanced CRM** that integrates seamlessly with standard CRM DocTypes (Lead, Customer, Sales Order)

### 🔹 2. Custom Fields Added
Both **Lead** and **Customer** DocTypes were customized with:
- `boid` (BOID)
- `pan_number` (PAN)
- `bank_account_number`
- `ifsc_code`
- `verification_log` (Child Table)

### 🔹 3. New DocTypes Created

#### 🧾 Financial Verification Settings *(Singleton DocType)*
- Stores mock API endpoints and API keys for PAN and IFSC verification  
- Allows admin updates without code changes  

#### 📋 Verification Log *(Child DocType)*
- Tracks every verification attempt with:
  - **Verification Type:** PAN / IFSC  
  - **Status:** Success / Failed  
  - **Timestamp**
  - **API Response (JSON)**  

---

## ⚙️ 4. Server-Side Validation
Implemented validation hooks (`events.py`) to check:
- **PAN Number Format:** `[A-Z]{5}[0-9]{4}[A-Z]{1}`
- **IFSC Code Format:** `[A-Z]{4}0[A-Z0-9]{6}`

If a format is invalid → the form throws an error using `frappe.throw`.

---

## 🔗 5. API Verification Flow

### Backend (Python)
- Created whitelisted function `verify_pan_number` in `api.py`
- Reads mock API details from *Financial Verification Settings*
- Simulates an API call and returns a mock JSON response:
  ```json
  {"status": "valid", "full_name": "Mock Candidate Name"}
  ```
- Logs each verification in the **Verification Log** child table

### Frontend (Custom Script)
- Added **"Verify PAN"** button on both Lead and Customer forms  
- Triggered via `public/js/enhanced_lead.js`
- Uses `frappe.call` to invoke backend API and show `frappe.msgprint` response

---

## 6. Business Logic & Data Mapping

### Lead → Customer
When a Lead is converted to a Customer:
- All financial fields (BOID, PAN, IFSC, Bank Account) are auto-copied
- The entire **Verification Log** child table is mapped automatically

### Customer → Sales Order
When a Customer is selected on a Sales Order:
- Fetched validated `pan_number` and `bank_account_number`
- Auto-populated into read-only custom fields on the Sales Order form

---

## 7. How to Test the App

### Step 1: Create a Lead
Go to **CRM → Lead → New**  
Enter:
- **BOID**
- **PAN Number** (e.g. `ABCDE1234F`)
- **Bank Account Number**
- **IFSC Code** (e.g. `HDFC0001234`)

Click **Verify PAN** button → mock API verifies and logs the result

###  Step 2: Convert Lead → Customer
Click **Create → Customer**  
Verify that the Customer record automatically includes:
- BOID, PAN, Bank, IFSC
- Verification Log (copied from Lead)

### Step 3: Create a Sales Order
Go to **Selling → Sales Order → New**  
Select the newly created Customer  
Observe:
- `validated_pan_number` and `validated_bank_account_number` auto-filled

---

## Installation Guide

### Prerequisites
- Frappe/ERPNext installed and a site configured (e.g. `site1.local`)
- Bench is running inside your `frappe-bench` environment

### ⚙️ Steps
```bash
# Navigate to bench directory
cd ~/frappe-bench

# Get the Enhanced CRM app from the repository
bench get-app https://github.com/Shashank0769/frappe_enhanced_crm.git

# Install the app on your site
bench --site site1.local install-app enhanced_crm

# Restart bench
bench restart
```

Then open your site (e.g. `http://localhost:8000`) and explore the **CRM → Lead** module.

---

## 📁 Repository Structure
```markdown
enhanced_crm/
│
├── enhanced_crm/
│   ├── api.py
│   ├── events.py
│   ├── hooks.py
│   ├── __init__.py
│
├── public/
│   └── js/
│       └── enhanced_lead.js
│
├── config/
│   ├── desktop.py
│   ├── docs.py
│   └── __init__.py
│
├── templates/
│   └── __init__.py
│
├── modules.txt
├── patches.txt
└── README.md
```

---

## 🧑‍💻 Developer Notes
- All API verification responses are **mock responses** (no real API calls made)
- Regex-based validations ensure proper data entry before save
- Verification logs provide audit tracking for each verification action

---

## 👨‍🎓 Author
**Name:** Shashank C
**Assignment:** Enhanced CRM - Frappe Custom App  
**Framework:** Frappe  
**Version:** 15+  
**Date:** November 2025
