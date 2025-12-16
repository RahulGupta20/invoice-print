from django import template
from decimal import Decimal

register = template.Library()


@register.filter
def format_amount(value):
    """Format amount with Indian number format"""
    if value is None:
        return "0.00"
    num = Decimal(str(value))
    return f"{num:,.2f}"


@register.filter
def ird_status_class(status):
    """Get CSS class for IRD status"""
    status_map = {
        'synced': 'ird-status-chip synced',
        'pending': 'ird-status-chip pending',
        'failed': 'ird-status-chip failed',
        'cancelled': 'ird-status-chip cancelled',
    }
    return status_map.get(status.lower() if status else '', 'ird-status-chip')


@register.filter
def ird_status_label(status):
    """Get label for IRD status"""
    status_map = {
        'synced': 'IRD Synced',
        'pending': 'IRD Pending',
        'failed': 'IRD Failed',
        'cancelled': 'IRD Cancelled',
        'not_submitted': 'Not Submitted',
    }
    return status_map.get(status.lower() if status else '', 'IRD Status')
