from django.urls import path
from . import views

urlpatterns = [
    path('apply/', views.apply, name='apply'),
    path('status/', views.status, name='status'),
    path('dashboard/', views.dashboard, name='dashboard'),
    # Backward-compatible alias: some templates/users may still hit /applications/admin
    path('admin/', views.dashboard, name='admin_dashboard'),
    path('list/', views.application_list, name='application_list'),
    path('approve/<int:pk>/', views.approve_application, name='approve'),
    path('reject/<int:pk>/', views.reject_application, name='reject'),
]
