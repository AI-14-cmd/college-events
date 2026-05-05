"""
Seed script — creates sample events and admin user.
Run: python seed_data.py
"""
import os
import sys
import django

# Fix Windows console encoding
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_events.settings')
django.setup()

from django.contrib.auth.models import User
from events.models import Event
from django.utils import timezone
from datetime import timedelta

# Create admin if not exists
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@college.com', 'admin123')
    print("Admin user created - username: admin / password: admin123")
else:
    print("Admin user already exists.")

admin = User.objects.get(username='admin')

sample_events = [
    {
        'title': 'Annual Tech Fest 2025',
        'description': 'The biggest technology festival of the year! Showcasing innovations in AI, robotics, and software development. Competitions, workshops, and expert talks await you.',
        'date': timezone.now() + timedelta(days=7),
        'location': 'Main Auditorium, Block A',
    },
    {
        'title': 'Cultural Night & Dance Show',
        'description': 'An electrifying evening of music, dance, and cultural performances by students from all departments. Experience the diversity of talents at our college.',
        'date': timezone.now() + timedelta(days=14),
        'location': 'Open Air Theatre',
    },
    {
        'title': 'Inter-College Cricket Tournament',
        'description': 'The annual cricket championship begins! Teams from 12 colleges compete. Come cheer for your team and witness thrilling matches.',
        'date': timezone.now() + timedelta(days=3),
        'location': 'College Cricket Ground',
    },
    {
        'title': 'Hackathon 24H - Build for Impact',
        'description': '24-hour hackathon where students solve real-world problems using technology. Form teams of 2-4, choose a problem statement, and build solutions. Prizes worth 50,000 rupees!',
        'date': timezone.now() + timedelta(days=10),
        'location': 'Computer Science Lab, Block C',
    },
    {
        'title': 'Art Exhibition & Photography Contest',
        'description': 'Celebrate creativity at our annual art exhibition. Display your paintings, sculptures, and photographs. Public voting determines the winners.',
        'date': timezone.now() + timedelta(days=20),
        'location': 'Gallery Hall, Admin Block',
    },
]

for e in sample_events:
    if not Event.objects.filter(title=e['title']).exists():
        Event.objects.create(created_by=admin, **e)
        print(f"Created: {e['title']}")
    else:
        print(f"Already exists: {e['title']}")

print("\nDone! Sample data is ready.")
print("\nAdmin login: username=admin  password=admin123")
