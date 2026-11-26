from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Hund, User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (("Rolle", {"fields": ("is_trainer",)}),)
    list_display = UserAdmin.list_display + ("is_trainer",)


admin.site.register(Hund)