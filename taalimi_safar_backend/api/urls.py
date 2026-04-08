from django.urls import path, include
from rest_framework.routers import DefaultRouter

# Consolidated all imports from .views (REMOVED AUTH VIEWS)
from .views import (
    CourseViewSet,
    QuoteViewSet,
    ScholarshipCategoryViewSet,
    ScholarshipTypeViewSet,
    ScholarshipViewSet,
    SkillCategoryViewSet,
    SkillProgramViewSet,
    SkillModuleViewSet,
    ReligionViewSet, 
    ReligiousProgramViewSet,
    JobViewSet,                 
    InternshipViewSet,            
    InternshipCategoryViewSet,
    SchemeCategoryViewSet,
    SchemeViewSet,
    DiplomaCategoryViewSet,
    DiplomaProgramViewSet,
    DiplomaInstituteViewSet,
    DiplomaResourceViewSet,
    WomenCategoryViewSet,
    WomenProgramViewSet,
    ProgramVideoViewSet,
    ProgramResourceViewSet,
    SupportContactViewSet,
    SupportOrganizationViewSet,
    GovernmentSchemeViewSet,
    ProgramFAQViewSet,
    IndustryProgramViewSet,
    IndustryCategoryViewSet,
    ImportantCategoryViewSet,
    ImportantDateViewSet,
    ImportantProgramViewSet,
    # community
    CommunityFeedView,
    MyQuestionsView,
    SubmitQuestionView,
    AddAnswerView,
    ToggleVoteView
)

router = DefaultRouter()

# Academic & Quotes
router.register(r'courses', CourseViewSet, basename='course')
router.register(r'quotes', QuoteViewSet, basename='quote')

# Scholarships
router.register(r'scholarship-categories', ScholarshipCategoryViewSet)
router.register(r'scholarship-types', ScholarshipTypeViewSet)
router.register(r'scholarships', ScholarshipViewSet)

# Skill Development
router.register(r'skill-categories', SkillCategoryViewSet)
router.register(r'skill-programs', SkillProgramViewSet)
router.register(r'skill-modules', SkillModuleViewSet)

# Religious Studies
router.register(r'religions', ReligionViewSet, basename='religion')
router.register(r'religious-programs', ReligiousProgramViewSet, basename='religious-program')

# Jobs & Internships 
router.register(r'jobs', JobViewSet, basename='job')
router.register(r'internships', InternshipViewSet, basename='internship')
router.register(r'internship-categories', InternshipCategoryViewSet, basename='internship-category')

# Schemes
router.register(r'scheme-categories', SchemeCategoryViewSet, basename='scheme-category')
router.register(r'schemes', SchemeViewSet, basename='scheme') 

# Diplomas
router.register(r'diploma-categories', DiplomaCategoryViewSet, basename='diploma-category')
router.register(r'diploma-programs', DiplomaProgramViewSet, basename='diploma-program')
router.register(r'diploma-institutes', DiplomaInstituteViewSet, basename='diploma-institute')
router.register(r'diploma-resources', DiplomaResourceViewSet, basename='diploma-resource')

# Women's Empowerment
router.register(r'women-categories', WomenCategoryViewSet)
router.register(r'women-programs', WomenProgramViewSet)
router.register(r'videos', ProgramVideoViewSet)
router.register(r'resources', ProgramResourceViewSet)
router.register(r'contacts', SupportContactViewSet)
router.register(r'organizations', SupportOrganizationViewSet)
router.register(r'government-schemes', GovernmentSchemeViewSet) 

# Career & Industry
router.register(r'industry-categories', IndustryCategoryViewSet, basename='industry-category')
router.register(r'industry-programs', IndustryProgramViewSet, basename='industry-program')

# Important Dates
router.register(r'important-categories', ImportantCategoryViewSet, basename='important-category')
router.register(r'important-programs', ImportantProgramViewSet, basename='important-program')
router.register(r'important-upcoming-dates', ImportantDateViewSet, basename='important-date')

urlpatterns = [
    
    path('', include(router.urls)),
    path('user/', include('user.urls')),
    path('community/feed/', CommunityFeedView.as_view(), name='community-feed'),
    path('community/my-questions/', MyQuestionsView.as_view(), name='my-questions'),
    path('community/submit/', SubmitQuestionView.as_view(), name='submit-question'),
    path('community/<str:pk>/answer/', AddAnswerView.as_view(), name='add-answer'),
    path('community/<str:pk>/vote/', ToggleVoteView.as_view(), name='toggle-vote'),
]