from django.contrib import admin
from .models import Food, Category, FoodImage

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'description']
    search_fields = ['name']
    ordering = ['name']

@admin.register(Food)
class FoodAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'available', 'created_at']
    list_filter = ['category', 'available', 'created_at']
    search_fields = ['name', 'description']
    list_editable = ['price', 'available']
    ordering = ['category', 'name']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'category', 'description')
        }),
        ('Pricing & Availability', {
            'fields': ('price', 'available')
        }),
        ('Legacy Image', {
            'fields': ('image',),
            'description': 'Single image field (legacy support)'
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

@admin.register(FoodImage)
class FoodImageAdmin(admin.ModelAdmin):
    list_display = ['food', 'caption', 'is_primary', 'created_at']
    list_filter = ['is_primary', 'created_at']
    search_fields = ['food__name', 'caption']
    list_editable = ['is_primary']
    ordering = ['-is_primary', 'created_at']
    
    fieldsets = (
        ('Image Information', {
            'fields': ('food', 'image', 'caption', 'is_primary')
        }),
    )
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('food')
