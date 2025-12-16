from django.urls import path
from . import views

app_name = 'invoices'

urlpatterns = [
    path('', views.invoice_list, name='invoice_list'),
    path('control-panel/<int:org_id>/', views.control_panel, name='control_panel'),
    path('api/control-panel/<int:org_id>/', views.control_panel_modal, name='control_panel_modal'),
    path('<str:invoice_number>/', views.invoice_preview, name='invoice_preview'),
    path('<str:invoice_number>/json/', views.invoice_json, name='invoice_json'),
]
