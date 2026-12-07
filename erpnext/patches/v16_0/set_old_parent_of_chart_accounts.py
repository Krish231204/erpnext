import frappe
from frappe.query_builder.functions import IfNull


def execute():
	"""Accounts created from a chart kept an empty old_parent, so their first save moved them to the
	end of their group. They already sit under their parent in the tree, so set old_parent to it."""
	account = frappe.qb.DocType("Account")
	(
		frappe.qb.update(account)
		.set(account.old_parent, account.parent_account)
		.where((IfNull(account.old_parent, "") == "") & (IfNull(account.parent_account, "") != ""))
	).run()
