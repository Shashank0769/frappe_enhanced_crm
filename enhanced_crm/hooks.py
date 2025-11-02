app_name = "enhanced_crm"
app_title = "Enhanced Crm"
app_publisher = "Shashank"
app_description = "Enhances the crm"
app_email = "shashank_ec@gmail.com"
app_license = "MIT"

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/enhanced_crm/css/enhanced_crm.css"
# app_include_js = "/assets/enhanced_crm/js/enhanced_crm.js"

# include js, css files in header of web template
# web_include_css = "/assets/enhanced_crm/css/enhanced_crm.css"
# web_include_js = "/assets/enhanced_crm/js/enhanced_crm.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "enhanced_crm/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "enhanced_crm.utils.jinja_methods",
# 	"filters": "enhanced_crm.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "enhanced_crm.install.before_install"
# after_install = "enhanced_crm.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "enhanced_crm.uninstall.before_uninstall"
# after_uninstall = "enhanced_crm.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "enhanced_crm.utils.before_app_install"
# after_app_install = "enhanced_crm.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "enhanced_crm.utils.before_app_uninstall"
# after_app_uninstall = "enhanced_crm.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "enhanced_crm.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"enhanced_crm.tasks.all"
# 	],
# 	"daily": [
# 		"enhanced_crm.tasks.daily"
# 	],
# 	"hourly": [
# 		"enhanced_crm.tasks.hourly"
# 	],
# 	"weekly": [
# 		"enhanced_crm.tasks.weekly"
# 	],
# 	"monthly": [
# 		"enhanced_crm.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "enhanced_crm.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "enhanced_crm.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "enhanced_crm.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["enhanced_crm.utils.before_request"]
# after_request = ["enhanced_crm.utils.after_request"]

# Job Events
# ----------
# before_job = ["enhanced_crm.utils.before_job"]
# after_job = ["enhanced_crm.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"enhanced_crm.auth.validate"
# ]
# Document Events
# ---------------
# Hook on document methods and events

doc_events = {
    "Lead": {
        "validate": "enhanced_crm.events.validate_financial_fields"
    },
    "Customer": {
        "validate": "enhanced_crm.events.validate_financial_fields"
    }
}

doctype_js = {
    "Lead": "public/js/enhanced_lead.js"
}
override_whitelisted_methods = {
    "erpnext.crm.doctype.lead.lead.make_customer": "enhanced_crm.api.make_customer_and_map"
}
