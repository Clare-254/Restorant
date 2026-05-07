from django.contrib import admin
from .models import Reservation, Table

@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ['user', 'date', 'time', 'guests', 'status', 'phone_number', 'created_at']
    list_filter = ['status', 'date', 'created_at']
    search_fields = ['user__username', 'phone_number']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Reservation Details', {
            'fields': ('user', 'date', 'time', 'guests', 'status')
        }),
        ('Contact Information', {
            'fields': ('phone_number', 'special_requests')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

@admin.register(Table)
class TableAdmin(admin.ModelAdmin):
    list_display = ['table_number', 'capacity', 'location']
    list_filter = ['location']
    search_fields = ['table_number', 'location']
    
    fieldsets = (
        ('Table Information', {
            'fields': ('table_number', 'capacity', 'location')
        }),
    )
