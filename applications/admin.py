from django.contrib import admin
from .models import Application

@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'internship_domain', 'status', 'created_at')
    list_filter = ('status', 'internship_domain')
    search_fields = ('full_name', 'user__username')
