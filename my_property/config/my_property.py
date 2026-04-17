
def get_data():
	return [
		{
			"label": _("My Property"),
			"icon": "fa fa-star",
			"items": [
				{
					"type": "doctype",
					"name": "Properties",
					"description": _("Project master."),
					"onboard": 1,
				},
				{
					"type": "doctype",
					"name": "Tenant",
					"route": "/app/List/Tenant",
					"description": _("Project activity / task."),
					"onboard": 1,
				}
            ]
        }
    ]