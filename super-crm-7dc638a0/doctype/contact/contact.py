Certainly! Below is the code for the `Contact` DocType in the "Contact Management" module, which is part of the `super-crm-7dc638a0` application.

### 1. Python Controller (`contact.py`)

```python
# contact.py

from frappe.model.document import Document
import frappe
from frappe import _

class Contact(Document):
    def validate(self):
        self.validate_email()
        self.validate_phone()

    def validate_email(self):
        if self.email and not frappe.utils.validate_email_address(self.email):
            frappe.throw(_("Please enter a valid email address."))

    def validate_phone(self):
        if self.phone and not self.phone.isdigit():
            frappe.throw(_("Phone number should only contain digits."))

    def before_save(self):
        self.full_name = f"{self.first_name} {self.last_name}".strip()

    def on_update(self):
        frappe.msgprint(_("Contact {0} has been updated.").format(self.full_name))
```

### 2. Client Script (`contact.js`)

```javascript
// contact.js

frappe.ui.form.on('Contact', {
    refresh: function(frm) {
        if (!frm.doc.__islocal) {
            frm.add_custom_button(__('Send Email'), function() {
                frappe.call({
                    method: 'frappe.core.doctype.communication.email.make',
                    args: {
                        recipients: frm.doc.email,
                        subject: __('Hello from Super CRM'),
                        message: __('This is a test email from Super CRM.')
                    },
                    callback: function(response) {
                        if (!response.exc) {
                            frappe.msgprint(__('Email sent successfully.'));
                        }
                    }
                });
            });
        }
    },
    email: function(frm) {
        if (frm.doc.email && !frappe.utils.validate_email(frm.doc.email)) {
            frappe.msgprint(__('Please enter a valid email address.'));
            frm.set_value('email', '');
        }
    }
});
```

### 3. Server Script (Optional)

If you need a server script for additional server-side logic, please specify the requirements, and I can generate it for you.

### Explanation

- **Python Controller (`contact.py`)**: This file contains the server-side logic for the `Contact` DocType. It includes validation for email and phone fields and sets a full name before saving the document.
  
- **Client Script (`contact.js`)**: This script handles client-side interactions. It adds a custom button to send an email and validates the email format on the client side.

These scripts follow Frappe's best practices and coding conventions, ensuring a robust and maintainable application. If you have any additional requirements or need further customization, feel free to ask!