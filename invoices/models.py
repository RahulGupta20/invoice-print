from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal


class Organization(models.Model):
    """Organization/Company details"""
    name = models.CharField(max_length=200)
    address = models.TextField()
    tax_id = models.CharField(max_length=100, help_text="PAN or Tax ID")
    phone = models.CharField(max_length=50)
    email = models.EmailField()
    website = models.URLField(blank=True, null=True)
    logo = models.ImageField(upload_to='logos/', blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = "Organizations"


class Invoice(models.Model):
    """Sales Invoice Model"""

    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('posted', 'Posted'),
        ('cancelled', 'Cancelled'),
    ]

    IRD_STATUS_CHOICES = [
        ('not_submitted', 'Not Submitted'),
        ('pending', 'Pending'),
        ('synced', 'Synced'),
        ('failed', 'Failed'),
        ('cancelled', 'Cancelled'),
    ]

    # Organization
    organization = models.ForeignKey(Organization, on_delete=models.PROTECT, related_name='invoices')

    # Invoice basics
    invoice_number = models.CharField(max_length=50, unique=True)
    invoice_date = models.DateField()
    due_date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    reference_number = models.CharField(max_length=100, blank=True, null=True)

    # Customer details
    customer_display_name = models.CharField(max_length=200)
    customer_code = models.CharField(max_length=50, blank=True, null=True)
    billing_address = models.TextField()
    shipping_address = models.TextField(blank=True, null=True)
    contact_person = models.CharField(max_length=100, blank=True, null=True)
    contact_phone = models.CharField(max_length=50, blank=True, null=True)
    contact_email = models.EmailField(blank=True, null=True)

    # Financial details
    payment_term_name = models.CharField(max_length=100, default='Net 30 Days')
    currency_code = models.CharField(max_length=10, default='NPR')
    exchange_rate = models.DecimalField(max_digits=12, decimal_places=4, default=Decimal('1.0000'))

    subtotal = models.DecimalField(max_digits=15, decimal_places=2, default=Decimal('0.00'))
    tax_total = models.DecimalField(max_digits=15, decimal_places=2, default=Decimal('0.00'))
    total = models.DecimalField(max_digits=15, decimal_places=2, default=Decimal('0.00'))
    base_currency_total = models.DecimalField(max_digits=15, decimal_places=2, default=Decimal('0.00'))

    # Additional details
    warehouse_name = models.CharField(max_length=200, blank=True, null=True)
    notes = models.TextField(blank=True, null=True)

    # IRD (Inland Revenue Department) e-billing fields
    ird_signature = models.TextField(blank=True, null=True)
    ird_ack_id = models.CharField(max_length=100, blank=True, null=True, verbose_name='IRD ACK ID')
    ird_status = models.CharField(max_length=20, choices=IRD_STATUS_CHOICES, default='not_submitted')
    ird_last_submitted_at = models.DateTimeField(blank=True, null=True)
    ird_fiscal_year_code = models.CharField(max_length=20, blank=True, null=True)
    ird_is_realtime = models.BooleanField(default=True)
    ird_digital_payment_amount = models.DecimalField(max_digits=15, decimal_places=2, blank=True, null=True)
    ird_digital_payment_txn_id = models.CharField(max_length=100, blank=True, null=True)
    ird_qr_data = models.TextField(blank=True, null=True)
    ird_reprint_count = models.IntegerField(default=0)
    ird_last_printed_at = models.DateTimeField(blank=True, null=True)
    ird_last_reprint_reason = models.CharField(max_length=200, blank=True, null=True)

    # Audit trail
    created_by = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    posted_at = models.DateTimeField(blank=True, null=True)
    updated_by = models.CharField(max_length=100, blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True)
    printed_by = models.CharField(max_length=100, blank=True, null=True)
    printed_at = models.DateTimeField(blank=True, null=True)

    def __str__(self):
        return f"{self.invoice_number} - {self.customer_display_name}"

    class Meta:
        ordering = ['-invoice_date', '-invoice_number']
        verbose_name = "Invoice"
        verbose_name_plural = "Invoices"


class InvoiceLine(models.Model):
    """Invoice line items"""

    invoice = models.ForeignKey(Invoice, on_delete=models.CASCADE, related_name='lines')
    line_number = models.IntegerField(validators=[MinValueValidator(1)])

    # Product details
    product_code = models.CharField(max_length=100)
    description = models.TextField()

    # Quantities and pricing
    quantity = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    unit_price = models.DecimalField(max_digits=15, decimal_places=2)
    discount_amount = models.DecimalField(max_digits=15, decimal_places=2, default=Decimal('0.00'))
    line_total = models.DecimalField(max_digits=15, decimal_places=2)

    # Tax
    tax_code = models.CharField(max_length=50, blank=True, null=True)
    tax_amount = models.DecimalField(max_digits=15, decimal_places=2, default=Decimal('0.00'))

    # Dimensions (cost tracking)
    cost_center = models.CharField(max_length=100, blank=True, null=True)
    department = models.CharField(max_length=100, blank=True, null=True)
    project = models.CharField(max_length=100, blank=True, null=True)
    dimension_value = models.CharField(max_length=200, blank=True, null=True)

    def __str__(self):
        return f"{self.invoice.invoice_number} - Line {self.line_number}"

    class Meta:
        ordering = ['line_number']
        unique_together = ['invoice', 'line_number']
        verbose_name = "Invoice Line"
        verbose_name_plural = "Invoice Lines"


class InvoiceConfiguration(models.Model):
    """Invoice report configuration for customizing sections and fields"""

    organization = models.OneToOneField(
        Organization,
        on_delete=models.CASCADE,
        related_name='invoice_config',
        help_text="Organization this configuration applies to"
    )

    # Section Visibility
    show_customer_code = models.BooleanField(default=True, help_text="Show customer code")
    show_billing_address = models.BooleanField(default=True, help_text="Show billing address")
    show_shipping_address = models.BooleanField(default=False, help_text="Show shipping address")
    show_contact_person = models.BooleanField(default=True, help_text="Show contact person")
    show_payment_term = models.BooleanField(default=True, help_text="Show payment term")
    show_currency = models.BooleanField(default=True, help_text="Show currency and exchange rate")
    show_warehouse = models.BooleanField(default=True, help_text="Show warehouse name")
    show_reference = models.BooleanField(default=True, help_text="Show reference number")
    show_due_date = models.BooleanField(default=True, help_text="Show due date")
    show_base_currency_total = models.BooleanField(default=True, help_text="Show base currency total")

    # Field Labels (Customizable)
    label_bill_to = models.CharField(max_length=50, default="Bill To", help_text="Label for billing section")
    label_invoice_no = models.CharField(max_length=50, default="Invoice No.", help_text="Label for invoice number")
    label_invoice_date = models.CharField(max_length=50, default="Invoice Date", help_text="Label for invoice date")
    label_due_date = models.CharField(max_length=50, default="Due Date", help_text="Label for due date")
    label_customer_code = models.CharField(max_length=50, default="Customer Code", help_text="Label for customer code")
    label_payment_term = models.CharField(max_length=50, default="Payment Term", help_text="Label for payment term")
    label_currency = models.CharField(max_length=50, default="Currency", help_text="Label for currency")
    label_warehouse = models.CharField(max_length=50, default="Warehouse", help_text="Label for warehouse")
    label_reference = models.CharField(max_length=50, default="Reference", help_text="Label for reference")
    label_status = models.CharField(max_length=50, default="Status", help_text="Label for invoice status")

    # Column Display Settings
    show_discount_column = models.BooleanField(default=True, help_text="Show discount column in line items")
    show_tax_column = models.BooleanField(default=True, help_text="Show tax column in line items")
    show_dimensions = models.BooleanField(default=True, help_text="Show cost center, department, project")
    show_product_code = models.BooleanField(default=True, help_text="Show product/item code column")

    # Section Visibility
    show_notes_section = models.BooleanField(default=True, help_text="Show notes section")
    show_ird_section = models.BooleanField(default=True, help_text="Show IRD e-billing section")
    show_audit_section = models.BooleanField(default=True, help_text="Show audit trail section")
    show_signature_section = models.BooleanField(default=True, help_text="Show signature section")

    # Default Layout
    LAYOUT_CHOICES = [
        ('modern', 'Modern A4'),
        ('traditional', 'Traditional Voucher'),
    ]
    default_layout = models.CharField(
        max_length=20,
        choices=LAYOUT_CHOICES,
        default='modern',
        help_text="Default invoice layout style"
    )

    # Company Branding
    show_logo = models.BooleanField(default=True, help_text="Show company logo")
    invoice_title = models.CharField(max_length=100, default="TAX INVOICE", help_text="Invoice document title")
    invoice_subtitle = models.CharField(max_length=200, default="VAT Compliant Sales Invoice", blank=True, help_text="Invoice subtitle")

    # Footer Text
    footer_note = models.TextField(
        blank=True,
        null=True,
        help_text="Custom footer note (e.g., payment instructions, terms)"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Invoice Config - {self.organization.name}"

    class Meta:
        verbose_name = "Invoice Configuration"
        verbose_name_plural = "Invoice Configurations"
