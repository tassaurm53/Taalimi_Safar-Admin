from django.contrib import admin
from .models import State, AboutUs, Feedback



# Keep your State admin if you have one!
@admin.register(State)
class StateAdmin(admin.ModelAdmin):
    list_display = ("name", "name_hi", "name_ur")

@admin.register(AboutUs)
class AboutUsAdmin(admin.ModelAdmin):
    list_display = ("__str__", "updated_at")

@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ("id", "get_user_name", "get_short_message", "created_at")
    
    readonly_fields = ("get_user_name", "get_user_email", "get_user_phone", "message", "created_at")
    fields = ("get_user_name", "get_user_email", "get_user_phone", "message", "created_at")
    
    def get_short_message(self, obj):
        return obj.message[:50] + "..." if len(obj.message) > 50 else obj.message
    get_short_message.short_description = "Feedback Preview"

    def get_user_name(self, obj):
        profile = getattr(obj.user, 'userprofile', None)
        return profile.full_name if profile and getattr(profile, 'full_name', None) else obj.user.username
    get_user_name.short_description = "User Name"

    def get_user_email(self, obj):
        return obj.user.email
    get_user_email.short_description = "User Email"

    def get_user_phone(self, obj):
        profile = getattr(obj.user, 'userprofile', None)
        return profile.phone_number if profile and getattr(profile, 'phone_number', None) else "Not Provided"
    get_user_phone.short_description = "Phone Number"
    
    def has_add_permission(self, request):
        return False