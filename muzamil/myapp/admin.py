from django.contrib import admin
from .models import Student

# Register your models here.


class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'age', 'branch', 'enrollment_date', 'is_active')
    list_filter = ('branch', 'is_active')
    search_fields = ('name', 'branch')
    ordering = ('name',)
    
admin.site.register(Student , StudentAdmin)
