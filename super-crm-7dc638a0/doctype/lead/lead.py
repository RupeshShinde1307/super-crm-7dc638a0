Certainly! Below is the code for the Frappe application based on the provided DocType schema for "Lead" in the "Lead Management" module.

### 1. Python Controller (`lead.py`)

```python
# lead_management/lead_management/doctype/lead/lead.py

from frappe.model.document import Document

class Lead(Document):
    def before_save(self):
        # Example: Automatically set the lead status to 'New' if not set
        if not self.status:
            self.status = 'New'
        
        # Example: Validate score to be within a certain range
        if self.score and (self.score < 0 or self.score > 100):
            frappe.throw(_("Score must be between 0 and 100"))
```

### 2. Client Script (`lead.js`)

```javascript
// lead_management/lead_management/doctype/lead/lead.js

frappe.ui.form.on('Lead', {
    refresh: function(frm) {
        // Example: Add a custom button to the form
        frm.add_custom_button(__('Convert to Opportunity'), function() {
            frappe.msgprint(__('This feature is coming soon!'));
        });
    },
    
    score: function(frm) {
        // Example: Show a message if the score is high
        if (frm.doc.score > 80) {
            frappe.msgprint(__('This lead has a high score!'));
        }
    }
});
```

### 3. Server Script (if requested)

If you need a server script for specific server-side logic, please specify the requirements. For now, here's a simple example of a server script that could be used to update the status of leads based on certain conditions:

```python
# Example Server Script: Update Lead Status
# This script can be triggered via a scheduled job or manually

import frappe

def update_lead_status():
    leads = frappe.get_all('Lead', filters={'status': 'New'}, fields=['name', 'score'])
    for lead in leads:
        if lead.score and lead.score > 50:
            frappe.db.set_value('Lead', lead.name, 'status', 'Qualified')
            frappe.db.commit()
```

### Notes:
- The Python controller includes a `before_save` method to set default values and validate fields.
- The Client Script adds a custom button and provides feedback based on the lead's score.
- The Server Script is an optional example for updating lead statuses based on conditions.

Make sure to adjust the paths and module names according to your application's structure. Also, ensure that you have the necessary permissions and roles configured for the DocType.