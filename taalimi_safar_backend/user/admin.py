from django.contrib import admin
from .models import UserProfile, PointTransaction, DailyLoginTracker 

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    # Since total_points is a real column now, you can just list it directly!
    list_display = ['id', 'user', 'custom_username', 'total_points']


admin.site.register(PointTransaction)
admin.site.register(DailyLoginTracker)