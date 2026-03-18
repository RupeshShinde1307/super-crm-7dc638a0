Certainly! Below is the code for the `Customer` DocType in the "Contact Management" module of the "super-crm-7dc638a0" application.

### 1. Python Controller (`customer.py`)

```python
# customer.py

from frappe.model.document import Document
import frappe

class Customer(Document):
    def validate(self):
        self.validate_email()

    def validate_email(self):
        if self.email and not frappe.utils.validate_email_address(self.email):
            frappe.throw(f"Invalid email address: {self.email}")

    def before_save(self):
        self.format_phone_number()

    def format_phone_number(self):
        if self.phone:
            # Example: Format phone number to (123) 456-7890
            self.phone = frappe.utils.format_phone(self.phone)

    def on_update(self):
        frappe.msgprint(f"Customer {self.customer_name} has been updated.")

    def on_trash(self):
        frappe.msgprint(f"Customer {self.customer_name} has been deleted.")
```

### 2. Client Script (`customer.js`)

```javascript
// customer.js

frappe.ui.form.on('Customer', {
    refresh: function(frm) {
        if (!frm.is_new()) {
            frm.add_custom_button(__('Send Email'), function() {
                frappe.call({
                    method: 'frappe.core.doctype.communication.email.make',
                    args: {
                        recipients: frm.doc.email,
                        subject: __('Hello from Super CRM'),
                        content: __('Dear {0},<br><br>Thank you for being a valued customer.', [frm.doc.customer_name])
                    },
                    callback: function(response) {
                        frappe.msgprint(__('Email sent to {0}', [frm.doc.email]));
                    }
                });
            }, __('Actions'));
        }
    }
});
```

### 3. Server Script (Optional)

If you need a server script for specific server-side logic, please specify the requirements. For now, the Python controller handles basic validation and formatting.

### Explanation

- **Python Controller**: Handles server-side logic such as email validation and phone number formatting. It also provides hooks for actions like `on_update` and `on_trash`.
- **Client Script**: Adds a custom button to the form to send an email to the customer using Frappe's built-in email functionality.
- **Server Script**: Not included as no specific server-side logic was requested beyond the controller's capabilities.

These scripts follow Frappe's best practices and coding conventions, ensuring a robust and maintainable application.