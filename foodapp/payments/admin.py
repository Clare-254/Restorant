from django.contrib import admin
from .models import Payment, MpesaTransaction

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ['order', 'payment_method', 'amount', 'status', 'transaction_id', 'created_at']
    list_filter = ['payment_method', 'status', 'created_at']
    search_fields = ['order__id', 'transaction_id', 'phone_number']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Payment Information', {
            'fields': ('order', 'payment_method', 'amount', 'status')
        }),
        ('Transaction Details', {
            'fields': ('transaction_id', 'phone_number')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

@admin.register(MpesaTransaction)
class MpesaTransactionAdmin(admin.ModelAdmin):
    list_display = ['payment', 'merchant_request_id', 'checkout_request_id', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['merchant_request_id', 'checkout_request_id']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('M-Pesa Details', {
            'fields': ('payment', 'merchant_request_id', 'checkout_request_id')
        }),
        ('Response Information', {
            'fields': ('response_code', 'response_description', 'status')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
