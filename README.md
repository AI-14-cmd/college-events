# 🎓 College Event Management System

A full-stack web application for managing college events, built with **Django + Python + SQLite**.

## 🚀 Features

### Student Features
- Register & Login
- Browse all upcoming events
- Register for events (duplicate prevention)
- View "My Registered Events"
- Cancel registrations

### Admin Features
- Admin dashboard with stats
- Add / Edit / Delete events
- View participants per event

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python Django 6.x |
| Database | SQLite (Django ORM) |
| Auth | Django Authentication System |

## 📁 Project Structure

```
college events/
├── college_events/       # Project config
│   ├── settings.py
│   └── urls.py
├── events/               # Main app
│   ├── models.py         # Event & Registration models
│   ├── views.py          # All views
│   ├── urls.py           # URL routes
│   └── admin.py
├── templates/            # HTML templates
│   ├── base.html
│   ├── login.html
│   ├── register.html
│   ├── home.html
│   ├── my_events.html
│   ├── admin_dashboard.html
│   ├── event_form.html
│   └── participants.html
├── static/css/
│   └── style.css         # Full custom CSS
├── seed_data.py          # Sample data script
└── manage.py
```

## ⚙️ Setup & Run

```bash
# 1. Install dependencies
pip install django pillow

# 2. Run migrations
python manage.py migrate

# 3. Seed sample data + create admin
python seed_data.py

# 4. Start the server
python manage.py runserver
```

Open: **http://127.0.0.1:8000/**

## 🔑 Default Admin Login

```
Username: admin
Password: admin123
```

> ⚠️ Change the password before deploying to production!
