# Invoice Report Configuration Guide

Complete guide to customizing invoice reports using the `InvoiceConfiguration` model.

---

## Overview

The Invoice Configuration system allows you to customize how invoices are displayed for each organization. You can control:

- **Field Visibility**: Show/hide specific fields
- **Field Labels**: Customize labels for fields
- **Column Display**: Control which columns appear in line items
- **Section Visibility**: Show/hide entire sections
- **Layout & Branding**: Set default layout and customize titles
- **Footer Text**: Add custom payment instructions or terms

---

## Configuration Fields

### 1. Field Visibility Settings

Control which fields appear on the invoice:

| Field | Description | Default |
|-------|-------------|---------|
| `show_customer_code` | Display customer code in Bill To section |  True |
| `show_billing_address` | Display billing address |  True |
| `show_shipping_address` | Display shipping address | L False |
| `show_contact_person` | Display contact person details |  True |
| `show_payment_term` | Display payment term |  True |
| `show_currency` | Display currency and exchange rate |  True |
| `show_warehouse` | Display warehouse name |  True |
| `show_reference` | Display reference number |  True |
| `show_due_date` | Display invoice due date |  True |
| `show_base_currency_total` | Display base currency total |  True |

**Example**:
```
If show_customer_code = False, the "Customer Code: CUST-00045" line will not appear
```

### 2. Field Labels (Customizable Text)

Customize the labels displayed for each field:

| Label Field | Default Value | Where It Appears |
|-------------|---------------|------------------|
| `label_bill_to` | "Bill To" | Customer section header |
| `label_invoice_no` | "Invoice No." | Invoice number label |
| `label_invoice_date` | "Invoice Date" | Invoice date label |
| `label_due_date` | "Due Date" | Due date label |
| `label_customer_code` | "Customer Code" | Customer code label |
| `label_payment_term` | "Payment Term" | Payment term label |
| `label_currency` | "Currency" | Currency label |
| `label_warehouse` | "Warehouse" | Warehouse label |
| `label_reference` | "Reference" | Reference number label |
| `label_status` | "Status" | Invoice status label |

**Example**:
```
label_bill_to = "Bill To"      í Shows "Bill To" on invoice
label_bill_to = "Customer"     í Shows "Customer" instead
label_bill_to = "Sold To"      í Shows "Sold To" instead
```

### 3. Column Display Settings

Control which columns appear in the line items table:

| Column Setting | Description | Default |
|----------------|-------------|---------|
| `show_discount_column` | Show discount column in line items |  True |
| `show_tax_column` | Show tax column with code and amount |  True |
| `show_dimensions` | Show cost center, department, project pills |  True |
| `show_product_code` | Show product/item code column |  True |

**Result**:
```
When show_discount_column = False:
| # | Code | Description | Qty | Price | Total | Tax |  ê No Discount column

When show_discount_column = True:
| # | Code | Description | Qty | Price | Discount | Total | Tax |  ê Discount shown
```

### 4. Section Visibility

Show or hide entire invoice sections:

| Section Setting | Description | Default |
|-----------------|-------------|---------|
| `show_notes_section` | Display notes section with invoice notes |  True |
| `show_ird_section` | Display IRD e-billing information section |  True |
| `show_audit_section` | Display audit trail (created/updated/printed) |  True |
| `show_signature_section` | Display signature section at bottom |  True |

### 5. Layout & Branding

Customize the invoice appearance:

| Field | Description | Default | Options |
|-------|-------------|---------|---------|
| `default_layout` | Default invoice layout style | 'modern' | 'modern' or 'traditional' |
| `show_logo` | Display company logo |  True | True/False |
| `invoice_title` | Main invoice title | "TAX INVOICE" | Any text (max 100 chars) |
| `invoice_subtitle` | Invoice subtitle | "VAT Compliant Sales Invoice" | Any text (max 200 chars) |

**Example**:
```
invoice_title = "SALES INVOICE"
invoice_subtitle = "Customer Copy"
```

### 6. Footer Text

Add custom footer notes:

| Field | Description | Default |
|-------|-------------|---------|
| `footer_note` | Custom footer text for payment instructions or terms | Empty |

**Example**:
```
footer_note = "Payment due within 30 days. Late payments subject to 2% interest per month."
```

---

## How to Use

### Method 1: Django Admin Interface

1. **Access Admin Panel**:
   ```
   http://localhost:8080/admin/
   ```

2. **Navigate to Configurations**:
   - Go to "Invoices" section
   - Click "Invoice Configurations"

3. **Edit Configuration**:
   - Select the organization's configuration
   - Modify fields as needed
   - Save changes

4. **View Results**:
   - Open any invoice for that organization
   - Changes take effect immediately

### Method 2: Django Shell

```python
python3 manage.py shell

from invoices.models import Organization, InvoiceConfiguration

# Get organization
org = Organization.objects.get(name="Himalytix Pvt. Ltd.")

# Get or create configuration
config = InvoiceConfiguration.objects.get_or_create(organization=org)[0]

# Customize settings
config.show_discount_column = False
config.show_shipping_address = True
config.label_bill_to = "Sold To"
config.invoice_title = "SALES INVOICE"
config.default_layout = "traditional"
config.footer_note = "Thank you for your business!"

# Save changes
config.save()
```

### Method 3: Management Command

Initialize configurations for all organizations:

```bash
python3 manage.py init_invoice_config
```

Output:
```
Created configuration for: Himalytix Pvt. Ltd.

=== Summary ===
Created: 1
Existing: 0
Total: 1
```

---

## Configuration Examples

### Example 1: Simple Invoice (Minimal Fields)

**Use Case**: Simple B2C invoice with minimal information

```python
config.show_customer_code = False
config.show_shipping_address = False
config.show_warehouse = False
config.show_reference = False
config.show_dimensions = False
config.show_discount_column = False
config.show_audit_section = False
config.show_ird_section = False
config.invoice_title = "INVOICE"
config.invoice_subtitle = ""
config.save()
```

**Result**: Clean, simple invoice showing only essential information.

### Example 2: Detailed B2B Invoice

**Use Case**: Comprehensive invoice for B2B transactions

```python
config.show_customer_code = True
config.show_shipping_address = True
config.show_warehouse = True
config.show_reference = True
config.show_dimensions = True
config.show_discount_column = True
config.show_tax_column = True
config.show_audit_section = True
config.show_ird_section = True
config.invoice_title = "TAX INVOICE"
config.invoice_subtitle = "VAT Compliant - Original for Recipient"
config.footer_note = "Please pay within 30 days to account: 1234567890"
config.save()
```

**Result**: Comprehensive invoice with all details, suitable for audit and compliance.

### Example 3: Custom Labels (Localization)

**Use Case**: Customize labels for regional preferences

```python
config.label_bill_to = "Customer Details"
config.label_invoice_no = "Invoice #"
config.label_invoice_date = "Date"
config.label_due_date = "Payment Due"
config.label_customer_code = "Cust. ID"
config.label_payment_term = "Terms"
config.label_currency = "Curr."
config.label_warehouse = "Location"
config.label_reference = "Ref. No."
config.label_status = "Invoice Status"
config.save()
```

**Result**: Invoice with customized field labels matching your preferences.

### Example 4: Traditional Layout Default

**Use Case**: Organization prefers traditional voucher style

```python
config.default_layout = "traditional"
config.invoice_title = "SALES VOUCHER"
config.invoice_subtitle = "Original Copy"
config.save()
```

**Result**: All invoices default to traditional layout when opened.

---

## Integration with Views

The configuration is automatically applied in the `invoice_preview` view:

```python
def invoice_preview(request, invoice_number):
    invoice = get_object_or_404(Invoice, invoice_number=invoice_number)

    # Configuration is automatically loaded
    config = invoice.organization.invoice_config

    # Layout from query param or config default
    layout = request.GET.get('layout', config.default_layout)

    context = {
        'invoice': invoice,
        'lines': invoice.lines.all(),
        'layout': layout,
        'config': config,  # Available in template
    }

    return render(request, 'invoices/invoice_preview.html', context)
```

---

## Template Usage

In the Django template, you can use configuration variables:

```django
{# Check if customer code should be shown #}
{% if config.show_customer_code %}
    <div>{{ config.label_customer_code }}: {{ invoice.customer_code }}</div>
{% endif %}

{# Use custom title #}
<div class="inv-title">{{ config.invoice_title }}</div>
<div class="inv-subtitle">{{ config.invoice_subtitle }}</div>

{# Conditional column display #}
{% if config.show_discount_column %}
    <th>Discount</th>
{% endif %}

{# Custom footer note #}
{% if config.footer_note %}
    <div class="footer-note">{{ config.footer_note }}</div>
{% endif %}
```

---

## Database Schema

The `InvoiceConfiguration` model:

```python
class InvoiceConfiguration(models.Model):
    organization = models.OneToOneField(Organization)  # One config per org

    # Visibility flags (BooleanField)
    show_customer_code = models.BooleanField(default=True)
    # ... more fields ...

    # Custom labels (CharField)
    label_bill_to = models.CharField(max_length=50, default="Bill To")
    # ... more labels ...

    # Layout choice
    default_layout = models.CharField(choices=LAYOUT_CHOICES)

    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
```

---

## Benefits

 **Per-Organization Customization**: Each organization can have unique invoice formatting
 **No Code Changes**: Modify appearance through admin interface
 **Instant Updates**: Changes reflect immediately on invoices
 **Default Values**: Sensible defaults work out of the box
 **Flexible**: Support both B2B and B2C scenarios
 **Localization-Ready**: Customize labels for different languages
 **Audit-Friendly**: Track when configurations are created/updated

---

## Troubleshooting

### Problem: Configuration not found

**Error**: `InvoiceConfiguration.DoesNotExist`

**Solution**: Run the init command or create manually:
```bash
python3 manage.py init_invoice_config
```

### Problem: Changes not reflecting

**Solution**:
1. Clear browser cache (Ctrl+Shift+R)
2. Check you're editing the correct organization's config
3. Verify configuration was saved successfully

### Problem: Some fields still showing despite config

**Solution**: Template needs to be updated to respect the configuration. Check if the template has conditionals for that field.

---

## Future Enhancements

Planned features for invoice configuration:

- [ ] Multiple templates per organization
- [ ] Custom CSS styling options
- [ ] PDF generation settings
- [ ] Email template customization
- [ ] Column order customization
- [ ] Number format preferences (comma vs space separators)
- [ ] Date format preferences
- [ ] Language/locale settings

---

**Last Updated**: December 9, 2025
**Version**: 1.0
**Django Version**: 4.2.27