from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, OTP

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    # What columns show up on the main list page
    list_display = ('email', 'username', 'user_id', 'is_verified', 'is_active', 'date_joined')
    
    # Adds a search bar at the top
    search_fields = ('email', 'username', 'user_id')
    
    # Adds a filter sidebar on the right
    list_filter = ('is_verified', 'is_active', 'is_staff', 'date_joined')
    
    ordering = ('-date_joined',)

    # 🔥 This organizes the specific User Detail page into beautiful, clean sections
    fieldsets = (
        ('Account Details', {
            'fields': ('email', 'username', 'password', 'user_id')
        }),
        ('Status & Verification', {
            'fields': ('is_verified', 'is_active')
        }),
        ('Permissions (Staff Only)', {
            'fields': ('is_staff', 'is_superuser', 'groups', 'user_permissions'),
            'classes': ('collapse',) # Hides this section by default to keep it clean
        }),
        ('Important Dates', {
            'fields': ('last_login', 'date_joined')
        }),
    )

@admin.register(OTP)
class OTPAdmin(admin.ModelAdmin):
    # Makes the OTP table super easy to read
    list_display = ('email', 'otp', 'purpose', 'is_used', 'is_expired_status', 'created_at')
    list_filter = ('purpose', 'is_used', 'created_at')
    search_fields = ('email', 'otp')
    ordering = ('-created_at',)

    # Custom column to show a Red/Green boolean icon if it's expired
    def is_expired_status(self, obj):
        return obj.is_expired()
    is_expired_status.boolean = True
    is_expired_status.short_description = "Expired?"