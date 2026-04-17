// Copyright (c) 2026, Promise Christopher and contributors
// For license information, please see license.txt

frappe.ui.form.on("Property", {
	refresh(frm) {
        if (frm.doc.image) {

			frm.fields_dict['view_image'].wrapper.innerHTML = `<div  style="height:40%;"><img class="img-responsive" src="${frm.doc.image}"  width=450/></div>`

		} else {

			frm.fields_dict['view_image'].wrapper.innerHTML = '<div> No image selected </div>'
		}
	},
});


