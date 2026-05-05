from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import Event, Registration


# ─── AUTH VIEWS ─────────────────────────────────────────────────────────────

def register_view(request):
    """Allow new users to create an account."""
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password1 = request.POST.get('password1', '')
        password2 = request.POST.get('password2', '')

        if not username or not email or not password1:
            messages.error(request, 'All fields are required.')
        elif password1 != password2:
            messages.error(request, 'Passwords do not match.')
        elif User.objects.filter(username=username).exists():
            messages.error(request, 'Username already taken. Choose another.')
        elif len(password1) < 6:
            messages.error(request, 'Password must be at least 6 characters.')
        else:
            user = User.objects.create_user(username=username, email=email, password=password1)
            login(request, user)
            messages.success(request, f'Welcome, {username}! Your account was created successfully.')
            return redirect('home')

    return render(request, 'register.html')


def login_view(request):
    """Login existing users."""
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'login.html')


def logout_view(request):
    """Logout the current user."""
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('login')


# ─── STUDENT VIEWS ───────────────────────────────────────────────────────────

@login_required
def home_view(request):
    """Show all events to logged-in users."""
    events = Event.objects.all().order_by('date')
    # Find which events current user is registered for
    registered_event_ids = Registration.objects.filter(
        user=request.user
    ).values_list('event_id', flat=True)

    context = {
        'events': events,
        'registered_event_ids': list(registered_event_ids),
        'now': timezone.now(),
    }
    return render(request, 'home.html', context)


@login_required
def register_for_event(request, event_id):
    """Register the logged-in user for an event."""
    event = get_object_or_404(Event, id=event_id)

    if request.method == 'POST':
        # Check for duplicate registration
        already_registered = Registration.objects.filter(user=request.user, event=event).exists()
        if already_registered:
            messages.warning(request, f'You are already registered for "{event.title}".')
        elif event.date < timezone.now():
            messages.error(request, 'Cannot register for a past event.')
        else:
            Registration.objects.create(user=request.user, event=event)
            messages.success(request, f'Successfully registered for "{event.title}"! 🎉')

    return redirect('home')


@login_required
def my_events_view(request):
    """Show events the current user is registered for."""
    registrations = Registration.objects.filter(user=request.user).select_related('event')
    context = {
        'registrations': registrations,
        'now': timezone.now(),
    }
    return render(request, 'my_events.html', context)


@login_required
def cancel_registration(request, registration_id):
    """Cancel a registration."""
    registration = get_object_or_404(Registration, id=registration_id, user=request.user)
    if request.method == 'POST':
        event_title = registration.event.title
        registration.delete()
        messages.success(request, f'Registration for "{event_title}" has been cancelled.')
    return redirect('my_events')


# ─── ADMIN VIEWS ─────────────────────────────────────────────────────────────

def admin_required(view_func):
    """Decorator to restrict views to admin (staff) users only."""
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')
        if not request.user.is_staff:
            messages.error(request, 'Access denied. Admin privileges required.')
            return redirect('home')
        return view_func(request, *args, **kwargs)
    return wrapper


@admin_required
def admin_dashboard(request):
    """Admin dashboard showing all events."""
    events = Event.objects.all().order_by('-created_at')
    total_registrations = Registration.objects.count()
    context = {
        'events': events,
        'total_registrations': total_registrations,
        'total_events': events.count(),
    }
    return render(request, 'admin_dashboard.html', context)


@admin_required
def add_event(request):
    """Admin: Add a new event."""
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        date = request.POST.get('date', '')
        location = request.POST.get('location', '').strip()
        image_url = request.POST.get('image_url', '').strip()

        if not title or not description or not date or not location:
            messages.error(request, 'All fields are required.')
        else:
            Event.objects.create(
                title=title,
                description=description,
                date=date,
                location=location,
                image_url=image_url or None,
                created_by=request.user,
            )
            messages.success(request, f'Event "{title}" created successfully!')
            return redirect('admin_dashboard')

    return render(request, 'event_form.html', {'action': 'Add', 'event': None})


@admin_required
def edit_event(request, event_id):
    """Admin: Edit an existing event."""
    event = get_object_or_404(Event, id=event_id)

    if request.method == 'POST':
        event.title = request.POST.get('title', '').strip()
        event.description = request.POST.get('description', '').strip()
        event.date = request.POST.get('date', '')
        event.location = request.POST.get('location', '').strip()
        event.image_url = request.POST.get('image_url', '').strip() or None

        if not event.title or not event.description or not event.date or not event.location:
            messages.error(request, 'All fields are required.')
        else:
            event.save()
            messages.success(request, f'Event "{event.title}" updated successfully!')
            return redirect('admin_dashboard')

    return render(request, 'event_form.html', {'action': 'Edit', 'event': event})


@admin_required
def delete_event(request, event_id):
    """Admin: Delete an event."""
    event = get_object_or_404(Event, id=event_id)
    if request.method == 'POST':
        title = event.title
        event.delete()
        messages.success(request, f'Event "{title}" deleted successfully.')
    return redirect('admin_dashboard')


@admin_required
def event_participants(request, event_id):
    """Admin: View participants for a specific event."""
    event = get_object_or_404(Event, id=event_id)
    registrations = Registration.objects.filter(event=event).select_related('user').order_by('timestamp')
    context = {
        'event': event,
        'registrations': registrations,
    }
    return render(request, 'participants.html', context)
