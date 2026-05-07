from django.contrib import admin
from .models import Order, OrderItem

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ['price', 'total_price']
    
    def total_price(self, obj):
        return obj.get_total_price()
    total_price.short_description = 'Total Price'

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'order_type', 'status', 'total_price', 'final_price', 'created_at']
    list_filter = ['status', 'order_type', 'created_at']
    search_fields = ['user__username', 'id']
    readonly_fields = ['created_at', 'updated_at', 'final_price']
    inlines = [OrderItemInline]
    
    fieldsets = (
        ('Order Information', {
            'fields': ('user', 'order_type', 'status')
        }),
        ('Pricing', {
            'fields': ('total_price', 'delivery_fee', 'final_price')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ['order', 'food', 'quantity', 'price', 'total_price']
    list_filter = ['order__status', 'food__category']
    search_fields = ['food__name', 'order__id']
    readonly_fields = ['total_price']
    
    def total_price(self, obj):
        return obj.get_total_price()
    total_price.short_description = 'Total Price'
