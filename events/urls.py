from django.urls import path
from . import views

urlpatterns = [
    # Auth
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Student
    path('', views.home_view, name='home'),
    path('event/<int:event_id>/register/', views.register_for_event, name='register_event'),
    path('my-events/', views.my_events_view, name='my_events'),
    path('cancel/<int:registration_id>/', views.cancel_registration, name='cancel_registration'),

    # Admin
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin-dashboard/add/', views.add_event, name='add_event'),
    path('admin-dashboard/edit/<int:event_id>/', views.edit_event, name='edit_event'),
    path('admin-dashboard/delete/<int:event_id>/', views.delete_event, name='delete_event'),
    path('admin-dashboard/participants/<int:event_id>/', views.event_participants, name='event_participants'),
]
