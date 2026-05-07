from django.db import migrations, models


def create_known_books(apps, schema_editor):
    AssetCategory = apps.get_model('smart_library', 'AssetCategory')
    Asset = apps.get_model('smart_library', 'Asset')

    fiction_category, _ = AssetCategory.objects.get_or_create(
        name='Fiction',
        defaults={'description': 'Classic and contemporary fiction works.'}
    )
    self_help_category, _ = AssetCategory.objects.get_or_create(
        name='Self-Help',
        defaults={'description': 'Personal development and motivational books.'}
    )
    software_category, _ = AssetCategory.objects.get_or_create(
        name='Software & Technology',
        defaults={'description': 'Books covering programming, software engineering, and technology.'}
    )

    books = [
        {
            'title': "Harry Potter and the Sorcerer's Stone",
            'author': 'J.K. Rowling',
            'publisher': 'Bloomsbury',
            'publication_date': '1997-06-26',
            'isbn_issn': '9780747532699',
            'category': fiction_category,
            'description': 'The first book of the Harry Potter series introducing the young wizard.',
            'tags': 'Fantasy,Magic,Adventure',
        },
        {
            'title': '1984',
            'author': 'George Orwell',
            'publisher': 'Secker & Warburg',
            'publication_date': '1949-06-08',
            'isbn_issn': '9780451524935',
            'category': fiction_category,
            'description': 'A dystopian novel about totalitarianism and surveillance.',
            'tags': 'Dystopia,Political Fiction,Classic',
        },
        {
            'title': 'To Kill a Mockingbird',
            'author': 'Harper Lee',
            'publisher': 'J.B. Lippincott & Co.',
            'publication_date': '1960-07-11',
            'isbn_issn': '9780061120084',
            'category': fiction_category,
            'description': 'A powerful novel about justice and moral growth in the American South.',
            'tags': 'Classic,Law,Race',
        },
        {
            'title': 'The Alchemist',
            'author': 'Paulo Coelho',
            'publisher': 'HarperCollins',
            'publication_date': '1988-04-15',
            'isbn_issn': '9780061122415',
            'category': self_help_category,
            'description': 'A spiritual journey about following your dreams and listening to your heart.',
            'tags': 'Inspirational,Philosophy,Journey',
        },
        {
            'title': 'The Great Gatsby',
            'author': 'F. Scott Fitzgerald',
            'publisher': 'Charles Scribner\'s Sons',
            'publication_date': '1925-04-10',
            'isbn_issn': '9780743273565',
            'category': fiction_category,
            'description': 'A tragic story of love, wealth, and the American Dream in the 1920s.',
            'tags': 'Classic,Drama,American Literature',
        },
        {
            'title': 'Clean Code: A Handbook of Agile Software Craftsmanship',
            'author': 'Robert C. Martin',
            'publisher': 'Prentice Hall',
            'publication_date': '2008-08-01',
            'isbn_issn': '9780132350884',
            'category': software_category,
            'description': 'Practical advice on writing readable, maintainable, and clean software.',
            'tags': 'Programming,Software Engineering,Best Practices',
        },
    ]

    for book_data in books:
        Asset.objects.update_or_create(
            title=book_data['title'],
            author=book_data['author'],
            defaults={
                'description': book_data['description'],
                'asset_type': 'book',
                'category': book_data['category'],
                'publisher': book_data['publisher'],
                'publication_date': book_data['publication_date'],
                'isbn_issn': book_data['isbn_issn'],
                'format_type': 'Hardcover',
                'language': 'English',
                'location': 'Main Branch',
                'shelf_number': 'A1',
                'quantity': 3,
                'status': 'available',
                'availability': True,
                'tags': book_data['tags'],
                'rating': 4,
            }
        )


class Migration(migrations.Migration):

    dependencies = [
        ('smart_library', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_known_books),
    ]
