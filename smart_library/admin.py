from django.contrib import admin
from django.utils.html import format_html
from .models import Asset, AssetCategory, Checkout


@admin.register(AssetCategory)
class AssetCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'description']
    search_fields = ['name']
    ordering = ['name']


@admin.register(Asset)
class AssetAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'asset_type', 'category', 'status_badge', 'publication_date', 'views']
    list_filter = ['asset_type', 'status', 'category', 'availability', 'publication_date']
    search_fields = ['title', 'author', 'publisher', 'isbn_issn', 'tags']
    readonly_fields = ['date_added', 'last_updated', 'views']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'author', 'asset_type', 'category', 'description')
        }),
        ('Publication Details', {
            'fields': ('publisher', 'publication_date', 'isbn_issn', 'language')
        }),
        ('Asset Details', {
            'fields': ('format_type', 'file_url', 'file_size', 'location', 'shelf_number', 'quantity')
        }),
        ('Status and Management', {
            'fields': ('status', 'availability', 'rating', 'views', 'date_added', 'last_updated')
        }),
        ('Metadata', {
            'fields': ('tags',)
        }),
    )
    
    def status_badge(self, obj):
        """Display status with color coding."""
        colors = {
            'available': 'green',
            'checked_out': 'orange',
            'archived': 'red',
        }
        color = colors.get(obj.status, 'gray')
        return format_html(
            '<span style="color: {}; font-weight: bold;">{}</span>',
            color,
            obj.get_status_display()
        )
    status_badge.short_description = 'Status'


@admin.register(Checkout)
class CheckoutAdmin(admin.ModelAdmin):
    list_display = ['asset', 'user_name', 'checkout_date', 'due_date', 'return_date', 'overdue_badge']
    list_filter = ['checkout_date', 'return_date']
    search_fields = ['asset__title', 'user_name']
    readonly_fields = ['checkout_date']
    
    def overdue_badge(self, obj):
        """Display overdue status."""
        if obj.is_overdue():
            return format_html(
                '<span style="color: red; font-weight: bold;">OVERDUE</span>'
            )
        return 'On Time'
    overdue_badge.short_description = 'Status'
