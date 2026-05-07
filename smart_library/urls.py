from django.urls import path
from . import views

app_name = 'smart_library'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('assets/', views.AssetListView.as_view(), name='asset_list'),
    path('assets/<int:asset_id>/', views.AssetDetailView.as_view(), name='asset_detail'),
    path('categories/', views.CategoryListView.as_view(), name='category_list'),
    path('search/', views.SearchResultsView.as_view(), name='search_results'),
]
