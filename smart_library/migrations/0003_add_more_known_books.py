from django.db import migrations


def create_more_known_books(apps, schema_editor):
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
    history_category, _ = AssetCategory.objects.get_or_create(
        name='History',
        defaults={'description': 'Historical books and biographies.'}
    )
    science_category, _ = AssetCategory.objects.get_or_create(
        name='Science',
        defaults={'description': 'Books on science, nature, and discovery.'}
    )

    books = [
        {
            'title': 'Pride and Prejudice',
            'author': 'Jane Austen',
            'publisher': 'T. Egerton',
            'publication_date': '1813-01-28',
            'isbn_issn': '9780141439518',
            'category': fiction_category,
            'description': 'A classic novel about manners, marriage, and morality in early 19th century England.',
            'tags': 'Classic,Romance,Satire',
        },
        {
            'title': 'The Catcher in the Rye',
            'author': 'J.D. Salinger',
            'publisher': 'Little, Brown and Company',
            'publication_date': '1951-07-16',
            'isbn_issn': '9780316769488',
            'category': fiction_category,
            'description': 'A coming-of-age story about teenage confusion and rebellion.',
            'tags': 'Classic,Coming of Age,Young Adult',
        },
        {
            'title': 'Sapiens: A Brief History of Humankind',
            'author': 'Yuval Noah Harari',
            'publisher': 'Harper',
            'publication_date': '2011-02-04',
            'isbn_issn': '9780062316097',
            'category': history_category,
            'description': 'A sweeping history of humanity from the Stone Age to the modern era.',
            'tags': 'History,Anthropology,Science',
        },
        {
            'title': 'Thinking, Fast and Slow',
            'author': 'Daniel Kahneman',
            'publisher': 'Farrar, Straus and Giroux',
            'publication_date': '2011-10-25',
            'isbn_issn': '9780374275631',
            'category': science_category,
            'description': 'Insights into human decision-making and cognitive biases.',
            'tags': 'Psychology,Behavioral Science,Decision Making',
        },
        {
            'title': 'The Power of Habit',
            'author': 'Charles Duhigg',
            'publisher': 'Random House',
            'publication_date': '2012-02-28',
            'isbn_issn': '9780812981605',
            'category': self_help_category,
            'description': 'A guide to understanding how habits work and how to change them.',
            'tags': 'Habits,Productivity,Self-Improvement',
        },
        {
            'title': 'Deep Work',
            'author': 'Cal Newport',
            'publisher': 'Grand Central Publishing',
            'publication_date': '2016-01-05',
            'isbn_issn': '9781455586691',
            'category': self_help_category,
            'description': 'Strategies for focused success in a distracted world.',
            'tags': 'Focus,Productivity,Career',
        },
        {
            'title': 'The Pragmatic Programmer',
            'author': 'Andrew Hunt and David Thomas',
            'publisher': 'Addison-Wesley',
            'publication_date': '1999-10-30',
            'isbn_issn': '9780201616224',
            'category': software_category,
            'description': 'Software development best practices for pragmatic programmers.',
            'tags': 'Programming,Software Engineering,Best Practices',
        },
        {
            'title': 'Clean Architecture',
            'author': 'Robert C. Martin',
            'publisher': 'Prentice Hall',
            'publication_date': '2017-09-20',
            'isbn_issn': '9780134494166',
            'category': software_category,
            'description': 'Guidance on designing maintainable and scalable software architectures.',
            'tags': 'Software Architecture,Design,Engineering',
        },
        {
            'title': 'The Diary of a Young Girl',
            'author': 'Anne Frank',
            'publisher': 'Contact Publishing',
            'publication_date': '1947-06-25',
            'isbn_issn': '9780553296983',
            'category': history_category,
            'description': 'The personal diary of Anne Frank during World War II.',
            'tags': 'Memoir,History,World War II',
        },
        {
            'title': 'A Brief History of Time',
            'author': 'Stephen Hawking',
            'publisher': 'Bantam Books',
            'publication_date': '1988-04-01',
            'isbn_issn': '9780553380163',
            'category': science_category,
            'description': 'A landmark book on cosmology and the nature of the universe.',
            'tags': 'Physics,Cosmology,Science',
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
        ('smart_library', '0002_add_known_books'),
    ]

    operations = [
        migrations.RunPython(create_more_known_books),
    ]
