import frappe
import re
import json
from frappe.utils import now_datetime

@frappe.whitelist()
def verify_pan(pan, lead_name=None):
    """Mock PAN verification and log result"""
    if not re.match(r"^[A-Z]{5}[0-9]{4}[A-Z]{1}$", pan):
        return "Invalid PAN format. Must be like ABCDE1234F"

    # Simulated mock API response
    mock_response = {
        "status": "valid",
        "full_name": "Mock Candidate Name"
    }

    status = "Success" if mock_response["status"] == "valid" else "Failed"
    message = mock_response["full_name"]

    # Log result
    _log_verification(lead_name, "PAN", status, json.dumps(mock_response))

    if status == "Success":
        return f"✅ PAN Verified: {message}"
    else:
        return " PAN verification failed. Try again."


def _log_verification(lead_name, v_type, status, response):
    if not lead_name:
        frappe.throw("Lead name not provided for verification log")

    lead = frappe.get_doc("Lead", lead_name)
    lead.append("verification_log", {
        "verification_type": v_type,
        "status": status,
        "timestamp": frappe.utils.now_datetime(),
        "api_response": response[:1000]
    })
    lead.save(ignore_permissions=True)
    frappe.db.commit()

@frappe.whitelist()
def make_customer_and_map(source_name, target_doc=None):
    """
    Wrapper for ERPNext make_customer to copy financial fields and verification_log.
    This function calls the original make_customer and then copies fields + child rows.
    """
    # Import original make_customer depending on ERPNext version
    original_make_customer = None
    try:
        # ERPNext v13/14/15 path
        from erpnext.crm.doctype.lead.lead import make_customer as original_make_customer
    except Exception:
        try:
            from frappe.core.doctype.lead.lead import make_customer as original_make_customer
        except Exception:
            original_make_customer = None

    if original_make_customer is None:
        frappe.throw("Original make_customer not found. Check ERPNext import path.")

    # Call original function to create customer
    result = original_make_customer(source_name, target_doc=target_doc)

    # Determine created customer name
    created_customer_name = None
    if isinstance(result, dict):
        created_customer_name = result.get("customer") or result.get("name")
    else:
        try:
            created_customer_name = result.name
        except Exception:
            created_customer_name = None

    # If we couldn't determine customer name, try to find recent customer created from lead
    if not created_customer_name:
        # best-effort: find a Customer with link to this lead (not always present)
        created_customer = frappe.get_all("Customer", filters={"lead_name": source_name}, order_by="creation desc", limit_page_length=1)
        if created_customer:
            created_customer_name = created_customer[0].name

    # Copy fields and child rows
    if created_customer_name:
        try:
            lead = frappe.get_doc("Lead", source_name)
            customer = frappe.get_doc("Customer", created_customer_name)

            # Copy simple financial fields
            for f in ("boid", "pan_number", "bank_account_number", "ifsc_code"):
                if getattr(lead, f, None):
                    customer.set(f, lead.get(f))

            # Copy entire verification_log child table rows
            if getattr(lead, "verification_log", None):
                for row in lead.get("verification_log"):
                    customer.append("verification_log", {
                        "verification_type": row.get("verification_type"),
                        "status": row.get("status"),
                        "timestamp": row.get("timestamp") or now_datetime(),
                        "api_response": row.get("api_response")
                    })
            customer.save(ignore_permissions=True)
        except Exception:
            frappe.log_error(frappe.get_traceback(), "enhanced_crm.make_customer_and_map_error")

    return result


@frappe.whitelist()
def get_customer_financials(customer_name):
    """
    Return dict with validated pan_number and bank_account_number for Sales Order population.
    """
    if not customer_name:
        return {}
    try:
        customer = frappe.get_doc("Customer", customer_name)
        return {
            "pan_number": customer.get("pan_number") or "",
            "bank_account_number": customer.get("bank_account_number") or ""
        }
    except Exception:
        return {}