
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path(
        'add-transaction/',
        views.add_transaction,
        name='add_transaction'
    ),

    path(
        'register/',
        views.register,
        name='register'
    ),

    path(
        'delete-transaction/<int:transaction_id>/',
        views.delete_transaction,
        name='delete_transaction'
    ),

    path(
        'edit-transaction/<int:transaction_id>/',
        views.edit_transaction,
        name='edit_transaction'
    ),

    path(
        'add-budget/',
        views.add_budget,
        name='add_budget'
    ),

    path(
        'monthly-reports/',
        views.monthly_reports,
        name='monthly_reports'
    ),
    path('profile/', views.profile, name='profile'),
    path(
    'export-transactions/',
    views.export_transactions,
    name='export_transactions'
),


]
