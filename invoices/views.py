from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.db.models import Q
from .models import Invoice, InvoiceLine, InvoiceConfiguration


def invoice_preview(request, invoice_number):
    """Display invoice preview with configurable template"""
    invoice = get_object_or_404(Invoice.objects.select_related('organization'), invoice_number=invoice_number)
    lines = invoice.lines.all()

    # Get or create invoice configuration for the organization
    try:
        config = invoice.organization.invoice_config
    except InvoiceConfiguration.DoesNotExist:
        # Create default configuration if not exists
        config = InvoiceConfiguration.objects.create(organization=invoice.organization)

    # Get layout preference from query params or use default from config
    layout = request.GET.get('layout', config.default_layout)

    context = {
        'invoice': invoice,
        'lines': lines,
        'layout': layout,
        'config': config,  # Pass configuration to template
    }

    return render(request, 'invoices/invoice_preview.html', context)


def invoice_json(request, invoice_number):
    """API endpoint to get invoice data as JSON"""
    invoice = get_object_or_404(Invoice.objects.select_related('organization'), invoice_number=invoice_number)
    lines = invoice.lines.all()

    data = {
        'invoice': {
            'invoice_number': invoice.invoice_number,
            'invoice_date': invoice.invoice_date.isoformat(),
            'due_date': invoice.due_date.isoformat(),
            'status': invoice.status,
            'reference_number': invoice.reference_number,
            'payment_term_name': invoice.payment_term_name,
            'currency_code': invoice.currency_code,
            'exchange_rate': float(invoice.exchange_rate),
            'subtotal': float(invoice.subtotal),
            'tax_total': float(invoice.tax_total),
            'total': float(invoice.total),
            'base_currency_total': float(invoice.base_currency_total),
            'customer_display_name': invoice.customer_display_name,
            'customer_code': invoice.customer_code,
            'billing_address': invoice.billing_address,
            'shipping_address': invoice.shipping_address,
            'contact_person': invoice.contact_person,
            'contact_phone': invoice.contact_phone,
            'contact_email': invoice.contact_email,
            'notes': invoice.notes,
            'organization': {
                'name': invoice.organization.name,
                'address': invoice.organization.address,
                'tax_id': invoice.organization.tax_id,
                'phone': invoice.organization.phone,
                'email': invoice.organization.email,
                'website': invoice.organization.website,
            },
            'warehouse_name': invoice.warehouse_name,
            'ird_signature': invoice.ird_signature,
            'ird_ack_id': invoice.ird_ack_id,
            'ird_status': invoice.ird_status,
            'ird_last_submitted_at': invoice.ird_last_submitted_at.isoformat() if invoice.ird_last_submitted_at else None,
            'ird_fiscal_year_code': invoice.ird_fiscal_year_code,
            'ird_is_realtime': invoice.ird_is_realtime,
            'ird_digital_payment_amount': float(invoice.ird_digital_payment_amount) if invoice.ird_digital_payment_amount else None,
            'ird_digital_payment_txn_id': invoice.ird_digital_payment_txn_id,
            'ird_qr_data': invoice.ird_qr_data,
            'ird_reprint_count': invoice.ird_reprint_count,
            'ird_last_printed_at': invoice.ird_last_printed_at.isoformat() if invoice.ird_last_printed_at else None,
            'ird_last_reprint_reason': invoice.ird_last_reprint_reason,
            'created_by': invoice.created_by,
            'created_at': invoice.created_at.isoformat(),
            'posted_at': invoice.posted_at.isoformat() if invoice.posted_at else None,
            'updated_by': invoice.updated_by,
            'updated_at': invoice.updated_at.isoformat(),
            'printed_by': invoice.printed_by,
            'printed_at': invoice.printed_at.isoformat() if invoice.printed_at else None,
        },
        'lines': [
            {
                'line_number': line.line_number,
                'product_code': line.product_code,
                'description': line.description,
                'quantity': float(line.quantity),
                'unit_price': float(line.unit_price),
                'discount_amount': float(line.discount_amount),
                'line_total': float(line.line_total),
                'tax_code': line.tax_code,
                'tax_amount': float(line.tax_amount),
                'cost_center': line.cost_center,
                'department': line.department,
                'project': line.project,
                'dimension_value': line.dimension_value,
            }
            for line in lines
        ]
    }

    return JsonResponse(data)


def invoice_list(request):
    """Display list of all invoices with search and filter"""
    # Get search query
    search = request.GET.get('search', '')
    status_filter = request.GET.get('status', '')
    organization_filter = request.GET.get('organization', '')

    # Base queryset
    invoices = Invoice.objects.select_related('organization').all()

    # Apply search filter
    if search:
        invoices = invoices.filter(
            Q(invoice_number__icontains=search) |
            Q(customer_display_name__icontains=search) |
            Q(customer_code__icontains=search) |
            Q(reference_number__icontains=search)
        )

    # Apply status filter
    if status_filter:
        invoices = invoices.filter(status=status_filter)

    # Apply organization filter
    if organization_filter:
        invoices = invoices.filter(organization_id=organization_filter)

    # Order by date
    invoices = invoices.order_by('-invoice_date', '-invoice_number')

    # Get unique organizations for filter dropdown
    from .models import Organization
    organizations = Organization.objects.all()

    context = {
        'invoices': invoices,
        'organizations': organizations,
        'search': search,
        'status_filter': status_filter,
        'organization_filter': organization_filter,
        'status_choices': Invoice.STATUS_CHOICES,
    }

    return render(request, 'invoices/invoice_list.html', context)


def control_panel(request, org_id):
    """Control panel for configuring invoice template"""
    from .models import Organization

    organization = get_object_or_404(Organization, id=org_id)

    # Get or create configuration
    try:
        config = organization.invoice_config
    except InvoiceConfiguration.DoesNotExist:
        config = InvoiceConfiguration.objects.create(organization=organization)

    if request.method == 'POST':
        # Update configuration from POST data
        config.invoice_title = request.POST.get('invoice_title', config.invoice_title)
        config.invoice_subtitle = request.POST.get('invoice_subtitle', config.invoice_subtitle)
        config.default_layout = request.POST.get('default_layout', config.default_layout)
        config.footer_note = request.POST.get('footer_note', config.footer_note)

        # Field visibility - checkboxes
        config.show_customer_code = request.POST.get('show_customer_code') == 'on'
        config.show_billing_address = request.POST.get('show_billing_address') == 'on'
        config.show_shipping_address = request.POST.get('show_shipping_address') == 'on'
        config.show_contact_person = request.POST.get('show_contact_person') == 'on'
        config.show_payment_term = request.POST.get('show_payment_term') == 'on'
        config.show_currency = request.POST.get('show_currency') == 'on'
        config.show_warehouse = request.POST.get('show_warehouse') == 'on'
        config.show_reference = request.POST.get('show_reference') == 'on'
        config.show_due_date = request.POST.get('show_due_date') == 'on'
        config.show_base_currency_total = request.POST.get('show_base_currency_total') == 'on'

        # Column display
        config.show_product_code = request.POST.get('show_product_code') == 'on'
        config.show_discount_column = request.POST.get('show_discount_column') == 'on'
        config.show_tax_column = request.POST.get('show_tax_column') == 'on'
        config.show_dimensions = request.POST.get('show_dimensions') == 'on'

        # Section visibility
        config.show_notes_section = request.POST.get('show_notes_section') == 'on'
        config.show_ird_section = request.POST.get('show_ird_section') == 'on'
        config.show_audit_section = request.POST.get('show_audit_section') == 'on'
        config.show_signature_section = request.POST.get('show_signature_section') == 'on'

        # Field labels
        config.label_bill_to = request.POST.get('label_bill_to', config.label_bill_to)
        config.label_invoice_no = request.POST.get('label_invoice_no', config.label_invoice_no)
        config.label_invoice_date = request.POST.get('label_invoice_date', config.label_invoice_date)
        config.label_due_date = request.POST.get('label_due_date', config.label_due_date)
        config.label_customer_code = request.POST.get('label_customer_code', config.label_customer_code)
        config.label_payment_term = request.POST.get('label_payment_term', config.label_payment_term)
        config.label_currency = request.POST.get('label_currency', config.label_currency)
        config.label_warehouse = request.POST.get('label_warehouse', config.label_warehouse)
        config.label_reference = request.POST.get('label_reference', config.label_reference)

        config.save()

        # Return success message
        from django.contrib import messages
        messages.success(request, 'Configuration saved successfully! Your print settings have been updated.')

        return render(request, 'invoices/control_panel.html', {
            'organization': organization,
            'config': config,
            'saved': True
        })

    context = {
        'organization': organization,
        'config': config,
    }

    return render(request, 'invoices/control_panel.html', context)


def control_panel_modal(request, org_id):
    """API endpoint to fetch control panel content as partial HTML for sidebar modal"""
    from .models import Organization

    organization = get_object_or_404(Organization, id=org_id)

    # Get or create configuration
    try:
        config = organization.invoice_config
    except InvoiceConfiguration.DoesNotExist:
        config = InvoiceConfiguration.objects.create(organization=organization)

    context = {
        'organization': organization,
        'config': config,
        'is_modal': True,  # Flag to indicate this is being rendered in a modal
    }

    return render(request, 'invoices/control_panel_modal.html', context)
