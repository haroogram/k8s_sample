from django.contrib import admin
from .models import MemberPost


@admin.register(MemberPost)
class MemberPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'created_at')
