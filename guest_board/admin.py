from django.contrib import admin
from .models import GuestPost


@admin.register(GuestPost)
class GuestPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author_name', 'created_at')
