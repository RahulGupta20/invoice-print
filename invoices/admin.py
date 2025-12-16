from django.contrib import admin
from django.urls import reverse
from django.utils.html import format_html
from .models import Organization, Invoice, InvoiceLine, InvoiceConfiguration


class InvoiceLineInline(admin.TabularInline):
    model = InvoiceLine
    extra = 1
    fields = ['line_number', 'product_code', 'description', 'quantity', 'unit_price',
              'discount_amount', 'line_total', 'tax_code', 'tax_amount']


@admin.register(Organization)
class OrganizationAdmin(admin.ModelAdmin):
    list_display = ['name', 'tax_id', 'phone', 'email']
    search_fields = ['name', 'tax_id', 'email']
    fields = ['name', 'address', 'tax_id', 'phone', 'email', 'website', 'logo']


@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ['invoice_number', 'customer_display_name', 'invoice_date', 'total',
                    'status', 'ird_status', 'preview_link']
    list_filter = ['status', 'ird_status', 'invoice_date', 'organization']
    search_fields = ['invoice_number', 'customer_display_name', 'customer_code', 'reference_number']
    readonly_fields = ['created_at', 'updated_at']
    inlines = [InvoiceLineInline]

    fieldsets = [
        ('Organization', {
            'fields': ['organization']
        }),
        ('Invoice Information', {
            'fields': ['invoice_number', 'invoice_date', 'due_date', 'status', 'reference_number']
        }),
        ('Customer Details', {
            'fields': ['customer_display_name', 'customer_code', 'billing_address',
                       'shipping_address', 'contact_person', 'contact_phone', 'contact_email']
        }),
        ('Financial Details', {
            'fields': ['payment_term_name', 'currency_code', 'exchange_rate',
                       'subtotal', 'tax_total', 'total', 'base_currency_total']
        }),
        ('Additional Information', {
            'fields': ['warehouse_name', 'notes'],
            'classes': ['collapse']
        }),
        ('IRD E-Billing', {
            'fields': ['ird_status', 'ird_ack_id', 'ird_fiscal_year_code', 'ird_is_realtime',
                       'ird_digital_payment_amount', 'ird_digital_payment_txn_id',
                       'ird_qr_data', 'ird_reprint_count', 'ird_last_reprint_reason'],
            'classes': ['collapse']
        }),
        ('Audit Trail', {
            'fields': ['created_by', 'created_at', 'posted_at', 'updated_by', 'updated_at',
                       'printed_by', 'printed_at'],
            'classes': ['collapse']
        }),
    ]

    def preview_link(self, obj):
        if obj.pk:
            url = reverse('invoices:invoice_preview', args=[obj.invoice_number])
            return format_html('<a href="{}" target="_blank">View Preview</a>', url)
        return "-"
    preview_link.short_description = "Preview"


@admin.register(InvoiceLine)
class InvoiceLineAdmin(admin.ModelAdmin):
    list_display = ['invoice', 'line_number', 'product_code', 'quantity', 'unit_price', 'line_total']
    list_filter = ['invoice']
    search_fields = ['product_code', 'description', 'invoice__invoice_number']


@admin.register(InvoiceConfiguration)
class InvoiceConfigurationAdmin(admin.ModelAdmin):
    list_display = ['organization', 'invoice_title', 'default_layout', 'updated_at']
    list_filter = ['default_layout']
    search_fields = ['organization__name']

    fieldsets = [
        ('Organization', {
            'fields': ['organization'],
            'description': 'Select the organization this configuration applies to'
        }),
        ('Layout & Branding', {
            'fields': [
                'invoice_title', 'invoice_subtitle', 'default_layout', 'show_logo'
            ],
            'description': 'Customize the invoice title, subtitle and default layout'
        }),
        ('Bill To Section - Field Visibility', {
            'fields': [
                'show_customer_code', 'show_billing_address', 'show_shipping_address',
                'show_contact_person'
            ],
            'description': 'Control which customer fields are displayed in the Bill To section'
        }),
        ('Bill To Section - Field Labels', {
            'fields': [
                'label_bill_to', 'label_customer_code'
            ],
            'classes': ['collapse'],
            'description': 'Customize labels for Bill To section fields'
        }),
        ('Invoice Details Section - Field Visibility', {
            'fields': [
                'show_due_date', 'show_payment_term', 'show_currency',
                'show_warehouse', 'show_reference', 'show_base_currency_total'
            ],
            'description': 'Control which invoice detail fields are displayed'
        }),
        ('Invoice Details Section - Field Labels', {
            'fields': [
                'label_invoice_no', 'label_invoice_date', 'label_due_date',
                'label_payment_term', 'label_currency', 'label_warehouse',
                'label_reference', 'label_status'
            ],
            'classes': ['collapse'],
            'description': 'Customize labels for invoice detail fields'
        }),
        ('Table Column Display', {
            'fields': [
                'show_product_code', 'show_discount_column', 'show_tax_column', 'show_dimensions'
            ],
            'description': 'Control which columns are shown in the invoice line items table'
        }),
        ('Section Visibility', {
            'fields': [
                'show_notes_section', 'show_ird_section', 'show_audit_section', 'show_signature_section'
            ],
            'description': 'Control which sections are displayed on the invoice'
        }),
        ('Footer', {
            'fields': ['footer_note'],
            'description': 'Custom footer text (e.g., payment instructions, terms & conditions)'
        }),
    ]
