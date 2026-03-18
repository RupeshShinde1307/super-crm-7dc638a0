Certainly! Below is the code for the `Sales Pipeline` DocType based on the provided schema.

### 1. Python Controller (`sales_pipeline.py`)

```python
# sales_pipeline.py
from frappe.model.document import Document
import frappe
from frappe.utils import flt, today

class SalesPipeline(Document):
    def validate(self):
        self.validate_stage()
        self.validate_deal_value()
        self.validate_expected_close_date()

    def validate_stage(self):
        valid_stages = ["Lead", "Prospect", "Proposal", "Negotiation", "Closed Won", "Closed Lost"]
        if self.stage not in valid_stages:
            frappe.throw(f"Invalid stage: {self.stage}. Must be one of {', '.join(valid_stages)}.")

    def validate_deal_value(self):
        if flt(self.deal_value) <= 0:
            frappe.throw("Deal Value must be greater than zero.")

    def validate_expected_close_date(self):
        if self.expected_close_date < today():
            frappe.throw("Expected Close Date cannot be in the past.")
```

### 2. Client Script (`sales_pipeline.js`)

```javascript
// sales_pipeline.js
frappe.ui.form.on('Sales Pipeline', {
    refresh: function(frm) {
        frm.set_query('stage', function() {
            return {
                'options': [
                    'Lead',
                    'Prospect',
                    'Proposal',
                    'Negotiation',
                    'Closed Won',
                    'Closed Lost'
                ]
            };
        });
    },
    stage: function(frm) {
        if (frm.doc.stage === 'Closed Won') {
            frappe.msgprint(__('Congratulations on closing the deal!'));
        }
    }
});
```

### 3. Server Script (Optional)

If you need a server script for specific server-side logic, please specify the requirements. For now, the Python controller handles validation, which is typically sufficient for most DocType operations.

### Explanation

- **Python Controller**: This script includes validation methods to ensure that the `stage` is one of the predefined options, the `deal_value` is positive, and the `expected_close_date` is not in the past.
  
- **Client Script**: This script sets up a query for the `stage` field to limit the options available to the user. It also displays a congratulatory message when the stage is set to "Closed Won".

These scripts follow Frappe's best practices and coding conventions, ensuring a robust and user-friendly experience for managing sales pipelines. If you have any additional requirements or need further customization, feel free to ask!