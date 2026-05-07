from django.test import TestCase, Client
from django.urls import reverse
from .models import Asset, AssetCategory, Checkout
from datetime import date, timedelta


class AssetCategoryModelTest(TestCase):
    def setUp(self):
        self.category = AssetCategory.objects.create(
            name='Fiction',
            description='Fiction books'
        )
    
    def test_category_creation(self):
        self.assertEqual(self.category.name, 'Fiction')
        self.assertEqual(str(self.category), 'Fiction')


class AssetModelTest(TestCase):
    def setUp(self):
        self.category = AssetCategory.objects.create(name='Technology')
        self.asset = Asset.objects.create(
            title='Django for Beginners',
            author='William Vincent',
            asset_type='book',
            category=self.category,
            publisher='Django Books',
            publication_date=date(2023, 1, 1),
            isbn_issn='123-456-789',
            status='available',
            availability=True,
        )
    
    def test_asset_creation(self):
        self.assertEqual(self.asset.title, 'Django for Beginners')
        self.assertEqual(str(self.asset), 'Django for Beginners by William Vincent')
    
    def test_asset_string_representation(self):
        expected = f"{self.asset.title} by {self.asset.author}"
        self.assertEqual(str(self.asset), expected)
    
    def test_asset_ordering(self):
        Asset.objects.create(
            title='Python Basics',
            author='Mark Summerfield',
            asset_type='ebook',
            publication_date=date(2023, 6, 1),
        )
        assets = Asset.objects.all()
        self.assertEqual(assets[0].title, 'Python Basics')


class AssetViewsTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.category = AssetCategory.objects.create(name='Science')
        
        self.asset1 = Asset.objects.create(
            title='Python Programming',
            author='Guido van Rossum',
            asset_type='book',
            category=self.category,
            publisher='O\'Reilly',
            publication_date=date(2023, 1, 1),
            isbn_issn='123-456-789-0',
            status='available',
            availability=True,
        )
        
        self.asset2 = Asset.objects.create(
            title='JavaScript Guide',
            author='Kyle Simpson',
            asset_type='ebook',
            publication_date=date(2023, 6, 1),
            isbn_issn='987-654-321-0',
            status='available',
            availability=True,
        )
    
    def test_asset_list_view(self):
        response = self.client.get(reverse('smart_library:asset_list'))
        self.assertEqual(response.status_code, 200)
        self.assertIn('assets', response.context)
    
    def test_asset_search_by_title(self):
        response = self.client.get(reverse('smart_library:asset_list'), {'search': 'Python'})
        self.assertEqual(response.status_code, 200)
        assets = response.context['assets']
        self.assertEqual(assets.count(), 1)
        self.assertEqual(assets[0].title, 'Python Programming')
    
    def test_asset_search_case_insensitive(self):
        response = self.client.get(reverse('smart_library:asset_list'), {'search': 'python'})
        assets = response.context['assets']
        self.assertEqual(assets.count(), 1)
    
    def test_asset_search_by_author(self):
        response = self.client.get(reverse('smart_library:asset_list'), {'search': 'Kyle'})
        assets = response.context['assets']
        self.assertEqual(assets.count(), 1)
    
    def test_asset_filter_by_type(self):
        response = self.client.get(reverse('smart_library:asset_list'), {'type': 'book'})
        assets = response.context['assets']
        self.assertEqual(assets.count(), 1)
    
    def test_asset_list_sorting(self):
        response = self.client.get(reverse('smart_library:asset_list'), {'sort': 'title'})
        assets = list(response.context['assets'])
        self.assertEqual(assets[0].title, 'JavaScript Guide')
    
    def test_asset_detail_view(self):
        response = self.client.get(reverse('smart_library:asset_detail', args=[self.asset1.id]))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['asset'], self.asset1)
    
    def test_asset_view_increment(self):
        initial_views = self.asset1.views
        self.client.get(reverse('smart_library:asset_detail', args=[self.asset1.id]))
        self.asset1.refresh_from_db()
        self.assertEqual(self.asset1.views, initial_views + 1)
    
    def test_dashboard_view(self):
        response = self.client.get(reverse('smart_library:dashboard'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['total_assets'], 2)


class CheckoutModelTest(TestCase):
    def setUp(self):
        self.asset = Asset.objects.create(
            title='Test Book',
            author='Test Author',
            asset_type='book',
        )
        self.checkout = Checkout.objects.create(
            asset=self.asset,
            due_date=date.today() + timedelta(days=7),
            user_name='John Doe',
        )
    
    def test_checkout_creation(self):
        self.assertEqual(self.checkout.asset, self.asset)
        self.assertEqual(self.checkout.user_name, 'John Doe')
    
    def test_checkout_not_overdue(self):
        self.assertFalse(self.checkout.is_overdue())
    
    def test_checkout_overdue(self):
        overdue_checkout = Checkout.objects.create(
            asset=self.asset,
            due_date=date.today() - timedelta(days=1),
            user_name='Jane Doe',
        )
        self.assertTrue(overdue_checkout.is_overdue())
