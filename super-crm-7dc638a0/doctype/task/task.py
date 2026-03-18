Certainly! Below is the code for the Frappe application based on the provided DocType schema for "Task".

### 1. Python Controller (`task.py`)

```python
# task.py
from frappe.model.document import Document
import frappe
from frappe.utils import nowdate

class Task(Document):
    def validate(self):
        self.validate_due_date()
        self.set_default_status()

    def validate_due_date(self):
        if self.due_date and self.due_date < nowdate():
            frappe.throw("Due Date cannot be in the past.")

    def set_default_status(self):
        if not self.status:
            self.status = "Open"

    def on_update(self):
        self.notify_assigned_user()

    def notify_assigned_user(self):
        if self.assigned_to:
            user = frappe.get_doc("User", self.assigned_to)
            frappe.sendmail(
                recipients=[user.email],
                subject=f"Task Assigned: {self.task_name}",
                message=f"Dear {user.full_name},<br><br>You have been assigned a new task: {self.task_name}.<br>Due Date: {self.due_date}<br>Status: {self.status}<br><br>Regards,<br>Task Management Team"
            )
```

### 2. Client Script (`task.js`)

```javascript
// task.js
frappe.ui.form.on('Task', {
    refresh: function(frm) {
        if (!frm.doc.status) {
            frm.set_value('status', 'Open');
        }
    },
    due_date: function(frm) {
        if (frm.doc.due_date && frm.doc.due_date < frappe.datetime.get_today()) {
            frappe.msgprint(__('Due Date cannot be in the past.'));
            frm.set_value('due_date', null);
        }
    }
});
```

### 3. Server Script (Optional)

If you need a server script for additional functionality, such as a scheduled task to update statuses, please specify the requirements. Otherwise, the above code should cover the basic functionality for the "Task" DocType.

### Explanation

- **Python Controller (`task.py`)**: This file contains the server-side logic for the Task DocType. It includes validation for the due date, setting a default status, and sending an email notification to the assigned user when the task is updated.

- **Client Script (`task.js`)**: This script runs on the client side and ensures that the status is set to "Open" by default and validates the due date to ensure it is not set in the past.

These scripts follow Frappe's best practices and utilize its API for common tasks like sending emails and validating fields. If you have any additional requirements or need further customization, feel free to ask!