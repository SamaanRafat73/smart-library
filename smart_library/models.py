from django.db import models
from django.utils import timezone


class AssetCategory(models.Model):
    """Category classification for library assets."""
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name


class Asset(models.Model):
    """
    Base model for digital and physical library assets.
    Implements modular architecture for Software Reuse.
    """
    ASSET_TYPE_CHOICES = [
        ('book', 'Physical Book'),
        ('ebook', 'E-Book'),
        ('journal', 'Journal Article'),
        ('audio', 'Audio Book'),
        ('video', 'Video'),
        ('other', 'Other'),
    ]
    
    STATUS_CHOICES = [
        ('available', 'Available'),
        ('checked_out', 'Checked Out'),
        ('archived', 'Archived'),
    ]
    
    # Core Fields
    title = models.CharField(max_length=255, db_index=True)
    description = models.TextField(blank=True)
    asset_type = models.CharField(max_length=20, choices=ASSET_TYPE_CHOICES)
    category = models.ForeignKey(AssetCategory, on_delete=models.SET_NULL, null=True)
    
    # Author/Creator Information
    author = models.CharField(max_length=255)
    publisher = models.CharField(max_length=255, blank=True)
    publication_date = models.DateField(null=True, blank=True)
    
    # Asset Details
    isbn_issn = models.CharField(max_length=20, blank=True, unique=True)
    format_type = models.CharField(max_length=50, blank=True)
    language = models.CharField(max_length=50, default='English')
    
    # Digital Assets
    file_url = models.URLField(blank=True, null=True)
    file_size = models.CharField(max_length=50, blank=True)
    
    # Physical Assets
    location = models.CharField(max_length=255, blank=True)
    shelf_number = models.CharField(max_length=50, blank=True)
    quantity = models.IntegerField(default=1)
    
    # Status and Management
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='available')
    availability = models.BooleanField(default=True)
    date_added = models.DateTimeField(auto_now_add=True)
    last_updated = models.DateTimeField(auto_now=True)
    
    # Metadata
    tags = models.CharField(max_length=500, blank=True, help_text="Comma-separated tags")
    rating = models.IntegerField(default=0, help_text="Rating out of 5")
    views = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['-publication_date', 'title']
        indexes = [
            models.Index(fields=['title']),
            models.Index(fields=['author']),
            models.Index(fields=['status']),
            models.Index(fields=['asset_type']),
            models.Index(fields=['publication_date']),
        ]
    
    def __str__(self):
        return f"{self.title} by {self.author}"
    
    def get_display_type(self):
        return self.get_asset_type_display()
    
    def get_display_status(self):
        return self.get_status_display()


class Checkout(models.Model):
    """Track asset checkouts and returns."""
    asset = models.ForeignKey(Asset, on_delete=models.CASCADE, related_name='checkouts')
    checkout_date = models.DateTimeField(auto_now_add=True)
    due_date = models.DateField()
    return_date = models.DateField(null=True, blank=True)
    user_name = models.CharField(max_length=255)
    notes = models.TextField(blank=True)
    
    class Meta:
        ordering = ['-checkout_date']
    
    def __str__(self):
        return f"{self.asset.title} - {self.user_name}"
    
    def is_overdue(self):
        from datetime import date
        if not self.return_date and date.today() > self.due_date:
            return True
        return False
