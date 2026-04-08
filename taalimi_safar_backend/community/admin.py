from django.contrib import admin
from .models import Question, Vote, Category, Answer

# ==========================================
# 1. VIEW & DELETE EXISTING COMMENTS
# ==========================================
class ExistingAnswersInline(admin.TabularInline):
    model = Answer
    can_delete = True 
    
    fields = ("get_author_info", "text", "created_at")
    readonly_fields = ("get_author_info", "text", "created_at")
    
    verbose_name = "Saved Comment"
    verbose_name_plural = "1. Moderation: Existing Comments (Check box to Delete)"

    def get_author_info(self, obj):
        if obj and obj.user_id:
            if obj.is_admin:
                return f"🛡️ You (Admin)"
            return f"👤 {obj.user.username} ({obj.user.email})"
        return ""
    get_author_info.short_description = "Author Details"

    # 🔥 Prevents adding new comments here; keeps it strictly as a Read-Only list!
    def has_add_permission(self, request, obj):
        return False

# ==========================================
# 2. WRITE A NEW ADMIN REPLY
# ==========================================
class NewAdminReplyInline(admin.TabularInline):
    model = Answer
    extra = 1 
    
    fields = ("get_author_info", "text")
    readonly_fields = ("get_author_info",)
    exclude = ("user", "is_admin") 
    
    verbose_name = "New Reply"
    verbose_name_plural = "2. Write a New Admin Reply or Warning"

    def get_author_info(self, obj):
        return "✨ Type Reply Here ➡️"
    get_author_info.short_description = "Action"

    # 🔥 MAGIC TRICK: Hides existing comments from this section so it's just one clean, blank box!
    def get_queryset(self, request):
        return super().get_queryset(request).none()

# ==========================================
# 3. VIEW VOTES
# ==========================================
class VoteInline(admin.TabularInline):
    model = Vote
    fields = ("user", "value")
    readonly_fields = ("user", "value")
    can_delete = True
    
    def has_add_permission(self, request, obj):
        return False

# ==========================================
# 4. QUESTION ADMIN
# ==========================================
@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = (
        "id", "get_user_name", "get_short_text", 
        "get_category_name", "submission_type", 
        "is_approved", "created_at"
    )
    
    list_display_links = ("id", "get_user_name", "get_short_text")
    list_filter = ("submission_type", "is_approved", "category")
    search_fields = ("text_en", "user__username", "user__email")
    list_editable = ("is_approved",) 

    readonly_fields = (
        "get_user_name", "get_user_email", "get_user_phone", 
        "get_category_name", "submission_type", "text_en"
    )

    fields = (
        "get_user_name", "get_user_email", "get_user_phone", 
        "get_category_name", "submission_type", "text_en", "is_approved"
    )

    # 🔥 Loads all three sections in order!
    inlines = [ExistingAnswersInline, NewAdminReplyInline, VoteInline]

    def save_formset(self, request, form, formset, change):
        instances = formset.save(commit=False)
        for instance in instances:
            # Auto-assign Admin identity to any newly typed replies
            if isinstance(instance, Answer) and not instance.user_id:
                instance.user = request.user   
                instance.is_admin = True       
            instance.save()
            
        for obj in formset.deleted_objects:
            obj.delete()
        formset.save_m2m()

    # --- Helper Methods ---
    def get_short_text(self, obj):
        if len(obj.text_en) > 50:
            return obj.text_en[:50] + "..."
        return obj.text_en
    get_short_text.short_description = "Question Preview"

    def get_category_name(self, obj):
        if obj.category:
            category_translation = {
                "1": "Education", "2": "Skills", "3": "Career",
                "4": "Govt. Job", "5": "Exam Date", "6": "Business"
            }
            db_name = str(obj.category.name)
            return category_translation.get(db_name, db_name)
        return "No Category"
    get_category_name.short_description = "Category Name"

    def get_user_name(self, obj):
        profile = getattr(obj.user, 'userprofile', None)
        if profile and getattr(profile, 'full_name', None):
            return profile.full_name
        return obj.user.username
    get_user_name.short_description = "User Name"

    def get_user_email(self, obj):
        return obj.user.email
    get_user_email.short_description = "User Email"

    def get_user_phone(self, obj):
        profile = getattr(obj.user, 'userprofile', None)
        if profile and getattr(profile, 'phone_number', None):
            return profile.phone_number
        return "Not Provided"
    get_user_phone.short_description = "Phone Number"

# ==========================================
# OTHER MODELS
# ==========================================
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "code")

@admin.register(Answer)
class AnswerAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "question", "is_admin")