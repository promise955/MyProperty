from __future__ import unicode_literals
from frappe import _

def get_data():
	return [
		{
			"module_name": "My property",
			"color": "grey",
			"icon": "octicon octicon-cloud-upload",
			"type": "module",
			"label": _("My property")
            # "label": _("My property"),
            # "icon": "fa fa-building",
            # "items": [
            #     {
            #         "type": "doctype",
            #         "name": "Property",
            #         "label": _("Properties"),
            #         "icon": "fa fa-home",
            #     },
            # ]
		}
	]
