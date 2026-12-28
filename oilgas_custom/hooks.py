app_name = "oilgas_custom"
app_title = "OilGas Custom"
app_publisher = "Faircode Next"
app_description = "Customizations for the oilgas.com site"
app_email = "dev@example.com"
app_license = "mit"

# Apps
# ------------------

required_apps = ["erpnext"]

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "oilgas_custom",
# 		"logo": "/assets/oilgas_custom/logo.png",
# 		"title": "OilGas Custom",
# 		"route": "/oilgas_custom",
# 		"has_permission": "oilgas_custom.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/oilgas_custom/css/oilgas_custom.css"
# app_include_js = "/assets/oilgas_custom/js/oilgas_custom.js"

# include js, css files in header of web template
# web_include_css = "/assets/oilgas_custom/css/oilgas_custom.css"
# web_include_js = "/assets/oilgas_custom/js/oilgas_custom.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "oilgas_custom/public/scss/website"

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

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "oilgas_custom/public/icons.svg"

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

# automatically load and sync documents of this doctype from downstream apps
# importable_doctypes = [doctype_1]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "oilgas_custom.utils.jinja_methods",
# 	"filters": "oilgas_custom.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "oilgas_custom.install.before_install"
# after_install = "oilgas_custom.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "oilgas_custom.uninstall.before_uninstall"
# after_uninstall = "oilgas_custom.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "oilgas_custom.utils.before_app_install"
# after_app_install = "oilgas_custom.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "oilgas_custom.utils.before_app_uninstall"
# after_app_uninstall = "oilgas_custom.utils.after_app_uninstall"

# Build
# ------------------
# To hook into the build process

# after_build = "oilgas_custom.build.after_build"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "oilgas_custom.notifications.get_notification_config"

# Awesome Bar
# -----------
# Extra search results: list of dicts with label, description, route, index.
# route: ["List", "ToDo"], "/desk/docs/some/page", or "https://example.com"
# awesomebar_search = ["oilgas_custom.search.awesomebar_results"]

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
# 		"oilgas_custom.tasks.all"
# 	],
# 	"daily": [
# 		"oilgas_custom.tasks.daily"
# 	],
# 	"hourly": [
# 		"oilgas_custom.tasks.hourly"
# 	],
# 	"weekly": [
# 		"oilgas_custom.tasks.weekly"
# 	],
# 	"monthly": [
# 		"oilgas_custom.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "oilgas_custom.install.before_tests"

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "oilgas_custom.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "oilgas_custom.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "oilgas_custom.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["oilgas_custom.utils.before_request"]
# after_request = ["oilgas_custom.utils.after_request"]

# Job Events
# ----------
# before_job = ["oilgas_custom.utils.before_job"]
# after_job = ["oilgas_custom.utils.after_job"]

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
# 	"oilgas_custom.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []

# Asset barcodes
# --------------

fixtures = [{"dt": "Custom Field", "filters": [["module", "=", "OilGas Custom"]]}]

doc_events = {
	"Asset": {
		"before_insert": "oilgas_custom.asset_barcode.clear_on_split",
		"validate": "oilgas_custom.asset_barcode.validate_barcodes",
		"before_update_after_submit": "oilgas_custom.asset_barcode.validate_barcodes",
	}
}

jinja = {"methods": ["oilgas_custom.asset_barcode.asset_barcode_image"]}
