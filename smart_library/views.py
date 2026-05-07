from django.shortcuts import render, get_object_or_404
from django.views import View
from django.db.models import Q
from .models import Asset, AssetCategory, Checkout


class AssetListView(View):
    """
    Display list of all assets with search and filtering capabilities.
    Demonstrates Software Reuse through modular view design.
    Uses Field Lookups (icontains) for case-insensitive searching.
    """
    template_name = 'smart_library/asset_list.html'
    paginate_by = 12
    
    def get(self, request):
        # Get all assets
        assets = Asset.objects.all()
        
        # Get search query from request
        search_query = request.GET.get('search', '').strip()
        asset_type = request.GET.get('type', '')
        category_id = request.GET.get('category', '')
        status = request.GET.get('status', '')
        sort_by = request.GET.get('sort', '-publication_date')
        
        # Apply Field Lookups for search
        if search_query:
            # Case-insensitive search using icontains
            assets = assets.filter(
                Q(title__icontains=search_query) |
                Q(author__icontains=search_query) |
                Q(description__icontains=search_query) |
                Q(publisher__icontains=search_query) |
                Q(tags__icontains=search_query)
            )
        
        # Filter by asset type
        if asset_type:
            assets = assets.filter(asset_type=asset_type)
        
        # Filter by category
        if category_id:
            assets = assets.filter(category_id=category_id)
        
        # Filter by status/availability
        if status:
            assets = assets.filter(status=status)
        else:
            # Default: show only available assets
            assets = assets.filter(availability=True)
        
        # Apply sorting using order_by()
        if sort_by:
            assets = assets.order_by(sort_by)
        
        # Get categories for filter dropdown
        categories = AssetCategory.objects.all()
        
        context = {
            'assets': assets,
            'categories': categories,
            'search_query': search_query,
            'selected_type': asset_type,
            'selected_category': category_id,
            'selected_status': status,
            'selected_sort': sort_by,
            'total_results': assets.count(),
        }
        
        return render(request, self.template_name, context)


class AssetDetailView(View):
    """Display detailed view of a single asset."""
    template_name = 'smart_library/asset_detail.html'
    
    def get(self, request, asset_id):
        asset = get_object_or_404(Asset, pk=asset_id)
        
        # Increment view count
        asset.views += 1
        asset.save(update_fields=['views'])
        
        # Get related checkouts
        checkouts = asset.checkouts.all().order_by('-checkout_date')[:5]
        
        # Get similar assets based on category and type
        similar_assets = Asset.objects.filter(
            category=asset.category,
            asset_type=asset.asset_type
        ).exclude(pk=asset.pk).order_by('-publication_date')[:4]
        
        # Split tags if they exist
        tags = []
        if asset.tags:
            tags = [tag.strip() for tag in asset.tags.split(',') if tag.strip()]
        
        context = {
            'asset': asset,
            'checkouts': checkouts,
            'similar_assets': similar_assets,
            'tags': tags,
        }
        
        return render(request, self.template_name, context)


class CategoryListView(View):
    """Display assets grouped by category."""
    template_name = 'smart_library/category_list.html'
    
    def get(self, request):
        categories = AssetCategory.objects.all()
        
        # Build category data with asset counts
        category_data = []
        for category in categories:
            assets = category.asset_set.filter(availability=True).order_by('-publication_date')
            category_data.append({
                'category': category,
                'assets': assets[:6],  # Show top 6 assets per category
                'total_count': category.asset_set.count(),
            })
        
        context = {
            'category_data': category_data,
        }
        
        return render(request, self.template_name, context)


class SearchResultsView(View):
    """
    Advanced search view with multiple filter options.
    Demonstrates sophisticated use of Django ORM Field Lookups.
    """
    template_name = 'smart_library/search_results.html'
    
    def get(self, request):
        query = request.GET.get('q', '').strip()
        results = []
        
        if query:
            # Multi-field search using Q objects for OR logic
            results = Asset.objects.filter(
                Q(title__icontains=query) |
                Q(author__icontains=query) |
                Q(description__icontains=query) |
                Q(isbn_issn__icontains=query) |
                Q(publisher__icontains=query) |
                Q(tags__icontains=query)
            ).filter(
                availability=True
            ).order_by('-publication_date', 'title')
        
        context = {
            'search_query': query,
            'results': results,
            'result_count': results.count(),
        }
        
        return render(request, self.template_name, context)


def dashboard(request):
    """Dashboard view showing library statistics."""
    total_assets = Asset.objects.count()
    available_assets = Asset.objects.filter(availability=True).count()
    checked_out = Asset.objects.filter(status='checked_out').count()
    categories = AssetCategory.objects.count()
    
    # Get recent checkouts
    recent_checkouts = Checkout.objects.select_related('asset').order_by('-checkout_date')[:10]
    
    # Get most viewed assets
    popular_assets = Asset.objects.filter(availability=True).order_by('-views')[:5]
    
    # Get recent additions
    new_assets = Asset.objects.filter(availability=True).order_by('-date_added')[:5]
    
    context = {
        'total_assets': total_assets,
        'available_assets': available_assets,
        'checked_out': checked_out,
        'categories': categories,
        'recent_checkouts': recent_checkouts,
        'popular_assets': popular_assets,
        'new_assets': new_assets,
    }
    
    return render(request, 'smart_library/dashboard.html', context)
