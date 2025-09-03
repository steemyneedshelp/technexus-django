from django.contrib import admin
from .models import assignments

@admin.register(assignments)
class AssignmentsAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "date", "overdue", "created_by")
    list_filter = ("overdue", "date")
    search_fields = ("title", "description", "created_by__email")
