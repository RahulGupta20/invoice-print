from django.core.management.base import BaseCommand
from django.utils import timezone
from invoices.models import Organization, Invoice, InvoiceLine
from decimal import Decimal
from datetime import datetime, timedelta
import random


class Command(BaseCommand):
    help = 'Create bulk invoices for testing'

    def add_arguments(self, parser):
        parser.add_argument(
            '--count',
            type=int,
            default=10,
            help='Number of invoices to create'
        )

    def handle(self, *args, **options):
        count = options['count']
        
        # Get or create organization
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
        
        # Sample data for variation
        customers = [
            {'name': 'ABC Traders Pvt. Ltd.', 'code': 'CUST-00045', 'contact': 'Mr. Suresh Sharma'},
            {'name': 'XYZ Enterprises', 'code': 'CUST-00046', 'contact': 'Ms. Priya Singh'},
            {'name': 'Tech Solutions Inc.', 'code': 'CUST-00047', 'contact': 'Mr. Rajesh Patel'},
            {'name': 'Global Traders Ltd.', 'code': 'CUST-00048', 'contact': 'Ms. Anita Sharma'},
            {'name': 'Prime Industries', 'code': 'CUST-00049', 'contact': 'Mr. Vikram Kumar'},
            {'name': 'Modern Commerce', 'code': 'CUST-00050', 'contact': 'Mr. Deepak Verma'},
            {'name': 'Digital Services Corp.', 'code': 'CUST-00051', 'contact': 'Ms. Neha Iyer'},
            {'name': 'Innovation Hub Ltd.', 'code': 'CUST-00052', 'contact': 'Mr. Arjun Singh'},
        ]
        
        products = [
            {'code': 'CHAIR-PREMIUM-001', 'desc': 'Premium Office Chair - Mesh Back, Adjustable Height, Black', 'price': Decimal('7800.00')},
            {'code': 'DESK-WALNUT-140', 'desc': 'Workstation Desk 140cm - Walnut Finish, Metal Frame', 'price': Decimal('11500.00')},
            {'code': 'INSTALL-SVC-STD', 'desc': 'On-site Installation & Configuration (per workstation)', 'price': Decimal('1800.00')},
            {'code': 'MONITOR-4K-27', 'desc': '27" 4K Ultra HD Monitor - IPS Panel, USB-C', 'price': Decimal('45000.00')},
            {'code': 'KEYBOARD-MECH', 'desc': 'Mechanical Keyboard - RGB Backlit, Aluminum Frame', 'price': Decimal('8500.00')},
            {'code': 'MOUSE-WIRELESS', 'desc': 'Wireless Mouse - Ergonomic Design, High Precision', 'price': Decimal('2500.00')},
            {'code': 'CABINET-FILE-4DR', 'desc': 'Filing Cabinet - 4 Drawer, Steel, Lockable', 'price': Decimal('6500.00')},
            {'code': 'SUPPORT-ANNUAL', 'desc': 'Annual Technical Support & Maintenance', 'price': Decimal('15000.00')},
        ]
        
        statuses = ['draft', 'posted', 'paid', 'cancelled']
        
        created_count = 0
        start_date = datetime(2025, 1, 1)
        
        for i in range(count):
            # Generate unique invoice number
            invoice_num = f"SI-2025-{str(50 + i).zfill(5)}"
            
            # Check if invoice already exists
            if Invoice.objects.filter(invoice_number=invoice_num).exists():
                self.stdout.write(self.style.WARNING(f'Invoice {invoice_num} already exists, skipping'))
                continue
            
            # Select random customer
            customer = random.choice(customers)
            
            # Generate dates
            invoice_date = start_date + timedelta(days=i*5)
            due_date = invoice_date + timedelta(days=30)
            
            # Generate random amounts
            num_lines = random.randint(1, 4)
            subtotal = Decimal('0')
            
            # Create invoice
            invoice = Invoice.objects.create(
                organization=org,
                invoice_number=invoice_num,
                invoice_date=invoice_date.date(),
                due_date=due_date.date(),
                status=random.choice(statuses),
                reference_number=f'SO-2025-{str(50 + i).zfill(5)}',
                payment_term_name='Net 30 Days',
                currency_code='NPR',
                exchange_rate=Decimal('1.0000'),
                customer_display_name=customer['name'],
                customer_code=customer['code'],
                billing_address=f"{customer['name']}, Main Road, Birgunj, Parsa, Nepal",
                shipping_address='Head Office, Adarshnagar, Birgunj, Parsa, Nepal',
                contact_person=customer['contact'],
                contact_phone=f'+977-{random.randint(1, 99)}-{random.randint(100000, 999999)}',
                contact_email=f"contact@{customer['name'].lower().replace(' ', '')}.com",
                notes='Thank you for your business. Goods once sold are not returnable without prior approval.',
                warehouse_name='Central Warehouse Birgunj',
                ird_status='synced',
                ird_fiscal_year_code='2081/82',
                ird_is_realtime=True,
                created_by='bulk-import',
                posted_at=timezone.make_aware(datetime.combine(invoice_date, datetime.min.time())),
                updated_by='bulk-import',
            )
            
            # Create invoice lines
            for line_num in range(1, num_lines + 1):
                product = random.choice(products)
                quantity = Decimal(str(random.randint(1, 20)))
                unit_price = product['price']
                discount = Decimal(str(random.randint(0, 2000)))
                line_total = (quantity * unit_price) - discount
                tax_amount = line_total * Decimal('0.13')  # 13% VAT
                
                InvoiceLine.objects.create(
                    invoice=invoice,
                    line_number=line_num,
                    product_code=product['code'],
                    description=product['desc'],
                    quantity=quantity,
                    unit_price=unit_price,
                    discount_amount=discount,
                    line_total=line_total,
                    tax_code='VAT13',
                    tax_amount=tax_amount,
                    cost_center='General',
                    department='Sales',
                    project='Bulk Creation',
                    dimension_value='Segment: B2B'
                )
                
                subtotal += line_total
            
            # Update totals
            tax_total = subtotal * Decimal('0.13')
            total = subtotal + tax_total
            
            invoice.subtotal = subtotal
            invoice.tax_total = tax_total
            invoice.total = total
            invoice.base_currency_total = total
            invoice.save()
            
            created_count += 1
            self.stdout.write(
                self.style.SUCCESS(f'✓ Created invoice {created_count}/{count}: {invoice_num} for {customer["name"]}')
            )
        
        self.stdout.write(self.style.SUCCESS(f'\n✅ Successfully created {created_count} invoices!'))
