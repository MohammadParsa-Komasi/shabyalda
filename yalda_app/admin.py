from django.contrib import admin
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.html import format_html
from .models import YaldaItem, HafezFal

# رفع خطای ثبت مجدد کاربر
try:
    admin.site.unregister(User)
except admin.sites.NotRegistered:
    pass

@admin.register(User)
class CustomUserAdmin(BaseUserAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff')
    list_filter = ('is_staff', 'is_superuser', 'is_active')
    search_fields = ('username', 'email')

@admin.register(YaldaItem)
class YaldaItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'image_preview', 'created_at')
    search_fields = ('name',)
    list_filter = ('created_at',)
    ordering = ('-created_at',)

    def image_preview(self, obj):
        if obj.image_url:
            return format_html('<img src="{}" style="width: 40px; height: 40px; border-radius: 5px; object-fit: cover;">', obj.image_url)
        return "بدون تصویر"
    image_preview.short_description = 'تصویر'

@admin.register(HafezFal)
class HafezFalAdmin(admin.ModelAdmin):
    list_display = ('id', 'content_snippet', 'created_at')
    search_fields = ('content',)
    ordering = ('-created_at',)

    def content_snippet(self, obj):
        return obj.content[:50] + "..." if obj.content and len(obj.content) > 50 else obj.content
    content_snippet.short_description = 'خلاصه متن شعر'
