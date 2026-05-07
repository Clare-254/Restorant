from django.contrib import admin
from .models import Delivery, DeliveryArea

@admin.register(Delivery)
class DeliveryAdmin(admin.ModelAdmin):
    list_display = ['order', 'address', 'phone_number', 'delivery_fee', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['order__id', 'address', 'phone_number']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Delivery Information', {
            'fields': ('order', 'status', 'address', 'phone_number')
        }),
        ('Pricing & Timing', {
            'fields': ('delivery_fee', 'estimated_time')
        }),
        ('Additional Details', {
            'fields': ('delivery_notes',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

@admin.register(DeliveryArea)
class DeliveryAreaAdmin(admin.ModelAdmin):
    list_display = ['name', 'delivery_fee', 'estimated_time_minutes', 'is_available']
    list_filter = ['is_available']
    search_fields = ['name', 'description']
    
    fieldsets = (
        ('Area Information', {
            'fields': ('name', 'description')
        }),
        ('Delivery Details', {
            'fields': ('delivery_fee', 'estimated_time_minutes', 'is_available')
        }),
    )
