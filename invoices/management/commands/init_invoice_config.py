from django.core.management.base import BaseCommand
from invoices.models import Organization, InvoiceConfiguration


class Command(BaseCommand):
    help = 'Initialize invoice configurations for all organizations'

    def handle(self, *args, **kwargs):
        organizations = Organization.objects.all()

        if not organizations.exists():
            self.stdout.write(self.style.WARNING('No organizations found.'))
            return

        created_count = 0
        existing_count = 0

        for org in organizations:
            config, created = InvoiceConfiguration.objects.get_or_create(
                organization=org,
                defaults={
                    'default_layout': 'modern',
                    'invoice_title': 'TAX INVOICE',
                    'invoice_subtitle': 'VAT Compliant Sales Invoice',
                }
            )

            if created:
                created_count += 1
                self.stdout.write(self.style.SUCCESS(f'Created configuration for: {org.name}'))
            else:
                existing_count += 1
                self.stdout.write(self.style.WARNING(f'Configuration exists for: {org.name}'))

        self.stdout.write(self.style.SUCCESS(f'\n=== Summary ==='))
        self.stdout.write(self.style.SUCCESS(f'Created: {created_count}'))
        self.stdout.write(self.style.WARNING(f'Existing: {existing_count}'))
        self.stdout.write(self.style.SUCCESS(f'Total: {organizations.count()}'))
