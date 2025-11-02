import frappe, re

@frappe.whitelist()
def validate_financial_fields(doc, method=None):
    # PAN Validation
    if doc.pan_number and not re.match(r"^[A-Z]{5}[0-9]{4}[A-Z]{1}$", doc.pan_number):
        frappe.throw("Invalid PAN format. Must be like ABCDE1234F")
    
    # IFSC Validation
    if doc.ifsc_code and not re.match(r"^[A-Z]{4}0[A-Z0-9]{6}$", doc.ifsc_code):
        frappe.throw("Invalid IFSC format. Must be like HDFC0001234")
