frappe.ui.form.on('Lead', {
    refresh(frm) {
        frm.add_custom_button('Verify PAN', () => {
            const pan = frm.doc.pan_number;
            if (!pan) {
                frappe.msgprint('Please enter a PAN number first');
                return;
            }
            frappe.call({
                method: 'enhanced_crm.api.verify_pan',
                args: {
                    pan: pan,
                    lead_name: frm.doc.name
                },
                callback: function (r) {
                    if (r.message) {
                        frappe.msgprint(r.message);
                        frm.reload_doc();
                    }
                }
            });
        });
    }
});
