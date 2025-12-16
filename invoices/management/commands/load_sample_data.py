from django.core.management.base import BaseCommand
from django.utils import timezone
from invoices.models import Organization, Invoice, InvoiceLine
from decimal import Decimal
from datetime import datetime


class Command(BaseCommand):
    help = 'Load sample invoice data from demo JSON'

    def handle(self, *args, **kwargs):
        # Create Organization
        org, created = Organization.objects.get_or_create(
            name="Himalytix Pvt. Ltd.",
            defaults={
                'address': "Adarshnagar, Birgunj, Parsa, Nepal",
                'tax_id': "PAN: 123456789",
                'phone': "+977-51-123456",
                'email': "sales@dynamic.com.np",
                'website': "www.dynamic.com.np"
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS(f'Created organization: {org.name}'))
        else:
            self.stdout.write(self.style.WARNING(f'Organization already exists: {org.name}'))

        # Create Invoice
        invoice, created = Invoice.objects.get_or_create(
            invoice_number="SI-2025-00045",
            defaults={
                'organization': org,
                'invoice_date': datetime(2025, 1, 19).date(),
                'due_date': datetime(2025, 2, 18).date(),
                'status': 'posted',
                'reference_number': 'SO-2025-00023',
                'payment_term_name': 'Net 30 Days',
                'currency_code': 'NPR',
                'exchange_rate': Decimal('1.0000'),
                'subtotal': Decimal('729000.00'),
                'tax_total': Decimal('94770.00'),
                'total': Decimal('823770.00'),
                'base_currency_total': Decimal('823770.00'),
                'customer_display_name': 'ABC Traders Pvt. Ltd.',
                'customer_code': 'CUST-00045',
                'billing_address': 'ABC Traders Pvt. Ltd., Main Road, Birgunj, Parsa, Nepal',
                'shipping_address': 'Head Office, Adarshnagar, Birgunj, Parsa, Nepal',
                'contact_person': 'Mr. Suresh Sharma',
                'contact_phone': '+977-51-445566',
                'contact_email': 'suresh.sharma@abctraders.com',
                'notes': 'Thank you for your business. Goods once sold are not returnable without prior approval.',
                'warehouse_name': 'Central Warehouse  Birgunj',
                'ird_signature': 'IRD-SIGNATURE-STRING-BASE64',
                'ird_ack_id': 'EBILL-ACK-2025-000889',
                'ird_status': 'synced',
                'ird_last_submitted_at': timezone.make_aware(datetime(2025, 1, 19, 9, 15, 0)),
                'ird_fiscal_year_code': '2081/82',
                'ird_is_realtime': True,
                'ird_digital_payment_amount': Decimal('50000.00'),
                'ird_digital_payment_txn_id': 'KHALTI-TXN-88442211',
                'ird_qr_data': 'https://ird.gov.np/verify?ack=EBILL-ACK-2025-000889',
                'ird_reprint_count': 2,
                'ird_last_printed_at': timezone.make_aware(datetime(2025, 1, 19, 9, 20, 0)),
                'ird_last_reprint_reason': 'Customer copy reprint',
                'created_by': 'riteshn',
                'posted_at': timezone.make_aware(datetime(2025, 1, 19, 9, 13, 0)),
                'updated_by': 'erp-user',
                'printed_by': 'erp-user',
                'printed_at': timezone.make_aware(datetime(2025, 1, 19, 9, 23, 30))
            }
        )

        if created:
            self.stdout.write(self.style.SUCCESS(f'Created invoice: {invoice.invoice_number}'))

            # Create Invoice Lines
            lines_data = [
                {
                    'line_number': 1,
                    'product_code': 'CHAIR-PREMIUM-001',
                    'description': 'Premium Office Chair - Mesh Back, Adjustable Height, Black',
                    'quantity': Decimal('15.0'),
                    'unit_price': Decimal('7800.00'),
                    'discount_amount': Decimal('3000.00'),
                    'line_total': Decimal('114000.00'),
                    'tax_code': 'VAT13',
                    'tax_amount': Decimal('14820.00'),
                    'cost_center': 'Showroom',
                    'department': 'Sales',
                    'project': 'Birgunj Office Fitout',
                    'dimension_value': 'Segment: B2B'
                },
                {
                    'line_number': 2,
                    'product_code': 'DESK-WALNUT-140',
                    'description': 'Workstation Desk 140cm - Walnut Finish, Metal Frame',
                    'quantity': Decimal('6.0'),
                    'unit_price': Decimal('11500.00'),
                    'discount_amount': Decimal('0.00'),
                    'line_total': Decimal('69000.00'),
                    'tax_code': 'VAT13',
                    'tax_amount': Decimal('8970.00'),
                    'cost_center': 'Projects',
                    'department': 'Implementation',
                    'project': 'Birgunj Office Fitout',
                    'dimension_value': 'Segment: B2B'
                },
                {
                    'line_number': 3,
                    'product_code': 'INSTALL-SVC-STD',
                    'description': 'On-site Installation & Configuration (per workstation)',
                    'quantity': Decimal('15.0'),
                    'unit_price': Decimal('1800.00'),
                    'discount_amount': Decimal('1500.00'),
                    'line_total': Decimal('27000.00'),
                    'tax_code': 'VAT13',
                    'tax_amount': Decimal('3510.00'),
                    'cost_center': 'Services',
                    'department': 'Technical',
                    'project': 'Birgunj Office Fitout',
                    'dimension_value': 'Segment: Services'
                },
                {
                    'line_number': 4,
                    'product_code': 'LAPTOP-HP-PRO',
                    'description': 'HP ProBook 450 G9 - Intel Core i5, 8GB RAM, 256GB SSD, 15.6" Display with Windows 11 Pro License',
                    'quantity': Decimal('3.0'),
                    'unit_price': Decimal('95000.00'),
                    'discount_amount': Decimal('5000.00'),
                    'line_total': Decimal('285000.00'),
                    'tax_code': 'VAT13',
                    'tax_amount': Decimal('37050.00'),
                    'cost_center': 'IT',
                    'department': 'Procurement',
                    'project': 'Birgunj Office Fitout',
                    'dimension_value': 'Segment: Hardware'
                },
                {
                    'line_number': 5,
                    'product_code': 'MON-DELL-24',
                    'description': 'Dell 24" Full HD Monitor - IPS Panel, HDMI/DisplayPort, Height Adjustable Stand',
                    'quantity': Decimal('6.0'),
                    'unit_price': Decimal('18500.00'),
                    'discount_amount': Decimal('1500.00'),
                    'line_total': Decimal('111000.00'),
                    'tax_code': 'VAT13',
                    'tax_amount': Decimal('14430.00'),
                    'cost_center': 'IT',
                    'department': 'Procurement',
                    'project': 'Birgunj Office Fitout',
                    'dimension_value': 'Segment: Hardware'
                },
                {
                    'line_number': 6,
                    'product_code': 'KB-MOUSE-COMBO',
                    'description': 'Wireless Keyboard & Mouse Combo Set - Ergonomic Design, USB Receiver Included',
                    'quantity': Decimal('10.0'),
                    'unit_price': Decimal('2800.00'),
                    'discount_amount': Decimal('500.00'),
                    'line_total': Decimal('28000.00'),
                    'tax_code': 'VAT13',
                    'tax_amount': Decimal('3640.00'),
                    'cost_center': 'IT',
                    'department': 'Procurement',
                    'project': 'Birgunj Office Fitout',
                    'dimension_value': 'Segment: Accessories'
                },
                {
                    'line_number': 7,
                    'product_code': 'CAB-MGMT-KIT',
                    'description': 'Cable Management Kit - Including Cable Trays, Ties, and Under-Desk Organizers for Clean Workspace Setup',
                    'quantity': Decimal('15.0'),
                    'unit_price': Decimal('1200.00'),
                    'discount_amount': Decimal('0.00'),
                    'line_total': Decimal('18000.00'),
                    'tax_code': 'VAT13',
                    'tax_amount': Decimal('2340.00'),
                    'cost_center': 'Projects',
                    'department': 'Implementation',
                    'project': 'Birgunj Office Fitout',
                    'dimension_value': 'Segment: Accessories'
                },
                {
                    'line_number': 8,
                    'product_code': 'FILING-CAB-3D',
                    'description': 'Metal Filing Cabinet 3-Drawer - Lockable, Gray Color, Anti-Tilt Mechanism',
                    'quantity': Decimal('4.0'),
                    'unit_price': Decimal('15500.00'),
                    'discount_amount': Decimal('2000.00'),
                    'line_total': Decimal('62000.00'),
                    'tax_code': 'VAT13',
                    'tax_amount': Decimal('8060.00'),
                    'cost_center': 'Showroom',
                    'department': 'Sales',
                    'project': 'Birgunj Office Fitout',
                    'dimension_value': 'Segment: B2B'
                },
                {
                    'line_number': 9,
                    'product_code': 'WHITEBOARD-6X4',
                    'description': 'Magnetic Whiteboard 6x4 feet with Aluminum Frame, Includes Markers and Eraser',
                    'quantity': Decimal('2.0'),
                    'unit_price': Decimal('8500.00'),
                    'discount_amount': Decimal('500.00'),
                    'line_total': Decimal('17000.00'),
                    'tax_code': 'VAT13',
                    'tax_amount': Decimal('2210.00'),
                    'cost_center': 'Showroom',
                    'department': 'Sales',
                    'project': 'Birgunj Office Fitout',
                    'dimension_value': 'Segment: Supplies'
                },
                {
                    'line_number': 10,
                    'product_code': 'TRAIN-SETUP',
                    'description': 'Staff Training & System Setup - Comprehensive training session for new office equipment and workspace optimization best practices',
                    'quantity': Decimal('1.0'),
                    'unit_price': Decimal('25000.00'),
                    'discount_amount': Decimal('0.00'),
                    'line_total': Decimal('25000.00'),
                    'tax_code': 'VAT13',
                    'tax_amount': Decimal('3250.00'),
                    'cost_center': 'Services',
                    'department': 'Training',
                    'project': 'Birgunj Office Fitout',
                    'dimension_value': 'Segment: Services'
                }
            ]

            for line_data in lines_data:
                InvoiceLine.objects.create(invoice=invoice, **line_data)

            self.stdout.write(self.style.SUCCESS(f'Created {len(lines_data)} invoice lines'))
        else:
            self.stdout.write(self.style.WARNING(f'Invoice already exists: {invoice.invoice_number}'))

        self.stdout.write(self.style.SUCCESS('\nSample data loaded successfully!'))
        self.stdout.write(self.style.SUCCESS(f'View invoice at: /invoices/{invoice.invoice_number}/'))
