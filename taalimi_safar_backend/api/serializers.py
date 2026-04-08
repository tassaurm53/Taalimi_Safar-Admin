from rest_framework import serializers
from django.utils import timezone
# App Imports
from academics.models import Course
from quotes.models import Quote
from scholarships.models import Scholarship, ScholarshipCategory, ScholarshipType
from skill_development.models import SkillCategory, SkillProgram, SkillModule
from religious_studies.models import Religion, ReligiousProgram, ReligiousProgramSection, ReligiousProgramVideo, ReligiousProgramReference, ReligiousProgramFAQ
from internships.models import Internship, InternshipCategory
from jobs.models import Job, JobCategory
from schemes.models import Scheme, SchemeCategory
from diploma.models import DiplomaCategory, DiplomaProgram, DiplomaInstitute, DiplomaResource
from womens_empowerment.models import WomenCategory, WomenProgram, ProgramVideo, SupportContact, SupportOrganization, GovernmentScheme, WomensEmpowermentFAQ as WomenFAQ, ProgramResource as WomenResource
from important_dates.models import ImportantCategory, ImportantProgram, OfficialWebsite, ImportantDate, ApplicationStep, RequiredDocument, ExamStage, ExamPattern, ProgramSyllabus, PreparationStrategy, PreviousYearPaper, ImportantDateFAQ as Important_date_FAQ, Cutoff, AttemptLimit, ReservationBenefit
from career_industry.models import IndustryCategory, IndustryProgram, CareerPath, CareerRoadmap, Skill, Tool, LearningPlatform, HiringCity, IndustryProgramFAQ as IndustryFAQ, ProgramResource as IndustryResource
from community.models import Question, Category, Answer , Vote
# User & Auth Imports
from accounts.models import User
from user.models import UserProfile # <--- Correctly imported from your user models!

# COURSE SERIALIZER
class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = '__all__'
        
# QUOTES SERIALIZER
class QuoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Quote
        fields = ['id', 'text', 'author', 'text_hi', 'text_ur', 'active']

# SCHOLARSHIP TYPE SERIALIZER
class ScholarshipTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model= ScholarshipType
        fields = '__all__'

# SCHOLARSHIP CATEGORY SERIALIZER
class ScholarshipCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ScholarshipCategory
        fields= '__all__'

# SCHOLARSHIP SERIALIZER
class ScholarshipSerializer(serializers.ModelSerializer):
    class Meta:
        model = Scholarship
        fields = '__all__'

# SKILL MODULE SERIALIZER
class SkillModuleSerializer(serializers.ModelSerializer):
    class Meta:
        model = SkillModule
        fields = "__all__"

# SKILL PROGRAM SERIALIZER
class SkillProgramSerializer(serializers.ModelSerializer):
    modules = SkillModuleSerializer(many=True, read_only=True)
    category_name = serializers.CharField(source="category.name", read_only=True)
    class Meta:
        model = SkillProgram
        fields = "__all__"

# SKILL CATEGORY SERIALIZER
class SkillCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = SkillCategory
        fields = "__all__"        

# RELIGIOUS STUDIES
class ProgramSectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReligiousProgramSection
        fields = '__all__' 

class ProgramVideoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReligiousProgramVideo
        fields = '__all__' 

class ProgramReferenceSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReligiousProgramReference
        fields = '__all__'

class ProgramFAQSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReligiousProgramFAQ
        fields = '__all__'

class ReligiousProgramListSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReligiousProgram
        fields = '__all__'

class ReligionSerializer(serializers.ModelSerializer):
    programs = ReligiousProgramListSerializer(many=True, read_only=True)
    class Meta:
        model = Religion
        fields = '__all__' 

class ReligiousProgramDetailSerializer(serializers.ModelSerializer):
    sections = ProgramSectionSerializer(many=True, read_only=True)
    videos = ProgramVideoSerializer(many=True, read_only=True)
    references = ProgramReferenceSerializer(many=True, read_only=True)
    faqs = ProgramFAQSerializer(many=True, read_only=True)
    religion_name = serializers.CharField(source='religion.name', read_only=True)
    class Meta:
        model = ReligiousProgram
        fields = '__all__'

# Internship
class InternshipCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = InternshipCategory
        fields = '__all__'

class InternshipSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    category_image = serializers.ImageField(source='category.image', read_only=True)
    class Meta:
        model = Internship
        fields = [
            'id', 'title', 'organization_name', 'domain', 'internship_type',
            'mode', 'location', 'who_can_apply', 'course_required', 
            'skills_required', 'year_of_study', 'age_limit', 'duration',
            'start_date', 'stipend_amount', 'certificate_provided',
            'lor_provided', 'ppo_opportunity', 'responsibilities',
            'tools_technologies', 'learning_outcomes', 'application_mode',
            'application_link_or_email', 'last_date_to_apply', 'selection_process',
            'resume_required', 'portfolio_required', 'college_id_required',
            'cover_letter_required', 'brochure_pdf', 'hr_name', 'contact_email',
            'contact_phone', 'official_website', 'created_at', 'updated_at',
            'category', 'category_name', 'category_image',
            'title_hi', 'organization_name_hi', 'domain_hi', 'location_hi',
            'who_can_apply_hi', 'course_required_hi', 'duration_hi',
            'skills_required_hi', 'responsibilities_hi', 'tools_technologies_hi',
            'learning_outcomes_hi', 'selection_process_hi',
            'title_ur', 'organization_name_ur', 'domain_ur', 'location_ur',
            'who_can_apply_ur', 'course_required_ur', 'duration_ur',
            'skills_required_ur', 'responsibilities_ur', 'tools_technologies_ur',
            'learning_outcomes_ur', 'selection_process_ur'
        ]

# Job
class JobSerializer(serializers.ModelSerializer):
    location_state_name = serializers.CharField(source='location_state.name', read_only = True, allow_null = True)
    category_sector = serializers.CharField(source='category.get_sector_display', read_only = True, allow_null = True)
    organization_logo = serializers.ImageField(read_only=True)
    class Meta:
        model = Job
        fields = '__all__'

class JobCategorySerailizer(serializers.ModelSerializer):
    class Meta:
        model = JobCategory
        fields = '__all__'

# Scheme
class SchemeCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = SchemeCategory
        fields = '__all__'

class SchemeSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    category_name_hi = serializers.CharField(source='category.name_hi', read_only=True)
    category_name_ur = serializers.CharField(source='category.name_ur', read_only=True)
    class Meta:
        model = Scheme
        fields = '__all__'

# Diploma
class DiplomaResourceSerializer(serializers.ModelSerializer):
    class Meta:
        model = DiplomaResource
        fields = "__all__"

class DiplomaInstituteSerializer(serializers.ModelSerializer):
    class Meta:
        model = DiplomaInstitute
        fields = "__all__"

class DiplomaProgramSerializer(serializers.ModelSerializer):
    resources = DiplomaResourceSerializer(many=True, read_only=True)
    institutes = DiplomaInstituteSerializer(many=True, read_only=True)
    category_name = serializers.CharField(source='category.name', read_only=True)
    class Meta:
        model = DiplomaProgram
        fields = "__all__"

class DiplomaCategoryWithProgramsSerializer(serializers.ModelSerializer):
    programs = DiplomaProgramSerializer(many=True, read_only=True)
    class Meta:
        model = DiplomaCategory
        fields = "__all__" 

class DiplomaProgramDetailSerializer(serializers.ModelSerializer):
    institutes = DiplomaInstituteSerializer(many=True, read_only=True)
    resources = DiplomaResourceSerializer(many=True, read_only=True)
    class Meta:
        model = DiplomaProgram
        fields = "__all__"  

# Women's Empowerment
class ProgramVideoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProgramVideo
        fields = '__all__'

class ProgramResourceSerializer(serializers.ModelSerializer):
    class Meta:
        model = WomenResource
        fields = '__all__'

class SupportContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = SupportContact
        fields = '__all__'

class SupportOrganizationSerializer(serializers.ModelSerializer):
    class Meta:
        model = SupportOrganization
        fields = '__all__'

class GovernmentSchemeSerializer(serializers.ModelSerializer):
    class Meta:
        model = GovernmentScheme
        fields = '__all__'

class ProgramFAQSerializer(serializers.ModelSerializer):
    class Meta:
        model = WomenFAQ
        fields = '__all__'

class WomenProgramListSerializer(serializers.ModelSerializer):
    class Meta:
        model = WomenProgram
        fields = '__all__'

class WomenCategorySerializer(serializers.ModelSerializer):
    programs = WomenProgramListSerializer(many=True, read_only=True)
    class Meta:
        model = WomenCategory
        fields = '__all__'

class WomenProgramDetailSerializer(serializers.ModelSerializer):
    videos = ProgramVideoSerializer(many=True, read_only=True)
    resources = ProgramResourceSerializer(many=True, read_only=True)
    contacts = SupportContactSerializer(many=True, read_only=True)
    organizations = SupportOrganizationSerializer(many=True, read_only=True)
    schemes = GovernmentSchemeSerializer(many=True, read_only=True)
    faqs = ProgramFAQSerializer(many=True, read_only=True)
    category_name = serializers.CharField(source='category.title', read_only=True)
    class Meta:
        model = WomenProgram
        fields = '__all__'

# Career
class CareerPathSerializer(serializers.ModelSerializer):
    class Meta:
        model = CareerPath
        fields = '__all__'
    
class CareerRoadmapSerializer(serializers.ModelSerializer):
    class Meta:
        model = CareerRoadmap
        fields = '__all__'

class SkillSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skill
        fields = '__all__'

class ToolSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tool
        fields = '__all__'

class LearningPlatformSerializer(serializers.ModelSerializer):
    class Meta:
        model = LearningPlatform
        fields = '__all__'

class HiringCitySerializer(serializers.ModelSerializer):
    class Meta:
        model = HiringCity
        fields = '__all__'

class IndustryResourceSerializer(serializers.ModelSerializer):
    class Meta:
        model = IndustryResource
        fields = '__all__'

class IndustryFAQSerializer(serializers.ModelSerializer):
    class Meta:
        model = IndustryFAQ
        fields = '__all__'

class IndustryProgramSerializer(serializers.ModelSerializer):
    career_paths = CareerPathSerializer(many=True, read_only=True) 
    roadmaps = CareerRoadmapSerializer(many=True, read_only=True)
    skills = SkillSerializer(source='skill_set', many=True, read_only=True)
    tools = ToolSerializer(source='tool_set', many=True, read_only=True)
    platforms = LearningPlatformSerializer(source='learningplatform_set', many=True, read_only=True)
    hiring_cities = HiringCitySerializer(source='hiringcity_set', many=True, read_only=True)
    resources = IndustryResourceSerializer(source='programresource_set', many=True, read_only=True)
    faqs = IndustryFAQSerializer(source='Industryprogramfaq_set', many=True, read_only=True)
    class Meta:
        model = IndustryProgram
        fields = '__all__' 

class IndustryCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = IndustryCategory
        fields = '__all__'

# Important date
class OfficialWebsiteSerializeer(serializers.ModelSerializer):
    class Meta:
        model = OfficialWebsite
        fields = '__all__'

class ImportantDateSerializer(serializers.ModelSerializer):
    class Meta:
        model = ImportantDate
        fields = '__all__'
        
class ApplicationStepSerializer(serializers.ModelSerializer):
    class Meta:
        model = ApplicationStep
        fields = '__all__'
        
class RequiredDocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = RequiredDocument
        fields = '__all__'
        
class ExamStageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ExamStage
        fields = '__all__'
        
class ExamPatternSerializer(serializers.ModelSerializer):
    class Meta:
        model = ExamPattern
        fields = '__all__'
        
class ProgramSyllabusSerilizer(serializers.ModelSerializer):
    class Meta:
        model = ProgramSyllabus
        fields = '__all__'
        
class PrepartionStrategySerializer(serializers.ModelSerializer):
    class Meta:
        model = PreparationStrategy
        fields = '__all__'
        
class PreviousYearPaperSerializer(serializers.ModelSerializer):
    class Meta:
        model = PreviousYearPaper
        fields = '__all__'
        
class CutoffSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cutoff
        fields = '__all__'
        
class AttemptLimitSerializer(serializers.ModelSerializer):
    class Meta:
        model = AttemptLimit
        fields = '__all__'
        
class ReservationBenefitSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReservationBenefit
        fields = '__all__'
        
class ImportantDateFAQSerializer(serializers.ModelSerializer):
    class Meta:
        model = Important_date_FAQ
        fields = '__all__' 

class ImportantProgramSerilizer(serializers.ModelSerializer):
    Official_websites = OfficialWebsiteSerializeer(many=True, read_only=True, source='officialwebsite_set')
    important_dates = ImportantDateSerializer(many=True, read_only=True)
    application_steps = ApplicationStepSerializer(many=True, read_only=True)
    required_documents = RequiredDocumentSerializer(many=True, read_only=True, source='requireddocument_set')
    exam_stages = ExamStageSerializer(many=True, read_only=True)
    exam_patterns = ExamPatternSerializer(many=True, read_only = True)
    program_syllabus = ProgramSyllabusSerilizer(many=True,read_only=True)
    preparation_strategies = PrepartionStrategySerializer(many=True, read_only=True)
    previous_papers = PreviousYearPaperSerializer(many=True,read_only=True, source='previousyearpaper_set')
    cutoffs = CutoffSerializer(many=True, read_only=True, source='cutoff_set')
    attempt_limits = AttemptLimitSerializer(many=True, read_only=True, source='attemptlimit_set')
    reservation_benefits = ReservationBenefitSerializer(many=True, read_only=True, source='reservationbenefit_set')
    faqs = ImportantDateFAQSerializer(many=True, read_only=True, source='importantdatefaq_set')
    class Meta:
        model = ImportantProgram
        fields = '__all__'
        
class ImportantCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ImportantCategory
        fields = '__all__'

# ==========================================
# AUTH & PROFILE SERIALIZERS
# ==========================================

class SignupSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['email', 'username', 'password']
        extra_kwargs = {'password': {'write_only': True}}

class OTPSerializer(serializers.Serializer):
    email = serializers.EmailField()
    otp = serializers.CharField(max_length=6)

class ResetPasswordSerializer(serializers.Serializer):
    email = serializers.EmailField()
    otp = serializers.CharField(max_length=6)
    new_password = serializers.CharField(max_length=128)


class UserProfileSerializer(serializers.ModelSerializer):
    total_points = serializers.ReadOnlyField()
    
    # 🔥 Pulls email from the User model so Android can see it
    email = serializers.ReadOnlyField(source='user.email')
    
    # 🔥 Calculates days since last username change
    days_since_last_change = serializers.SerializerMethodField()

    class Meta:
        model = UserProfile
        fields = [
            'id', 
            'custom_username', 
            'email',
            'days_since_last_change',
            'full_name',              
            'dob', 
            'phone', 
            'gender', 
            'qualification',
            'profile_pic', 
            'bio', 
            'total_points', 
            'updated_at'
        ]
        read_only_fields = ['total_points']

    def get_days_since_last_change(self, obj):
        if obj.last_username_update:
            delta = timezone.now() - obj.last_username_update
            return delta.days
        return 999 # Safe default if never changed

class CommunityAnswerSerializer(serializers.ModelSerializer):
    author = serializers.CharField(source='user.username', read_only=True)
    author_profile_pic = serializers.SerializerMethodField()

    class Meta:
        model = Answer 
        fields = ['id', 'author', 'author_profile_pic', 'text', 'is_admin', 'created_at']

    def get_author_profile_pic(self, obj):
        try:
            # Check for 'profile' (consistent with our previous UserProfile setup)
            profile = getattr(obj.user, 'profile', None)
            if profile and profile.profile_pic:
                request = self.context.get('request')
                if request:
                    return request.build_absolute_uri(profile.profile_pic.url)
                return profile.profile_pic.url
        except Exception:
            return None
        return None

class CommunityQuestionSerializer(serializers.ModelSerializer):
    author = serializers.ReadOnlyField(source='user.username')
    category_name = serializers.ReadOnlyField(source='category.name')
    author_profile_pic = serializers.SerializerMethodField()
    target = serializers.SerializerMethodField()
    upvotes = serializers.SerializerMethodField()
    downvotes = serializers.SerializerMethodField()
    user_vote = serializers.SerializerMethodField()
    created_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M", read_only=True)
    answers = CommunityAnswerSerializer(many=True, read_only=True)

    class Meta:
        model = Question
        fields = [
            'id', 'author', 'author_profile_pic', 'target', 'category_name', 
            'submission_type', # 🔥 THE FIX: Added this so Django saves the app's choice!
            'text_en', 'upvotes', 'downvotes', 'user_vote', 'is_approved', 
            'answers', 'created_at'
        ]
        
        # 🔥 We make it write-only so it doesn't clutter the GET response 
        # (since you already use 'target' to read it in the app)
        extra_kwargs = {
            'submission_type': {'write_only': True}
        }

    # ... (Keep all your get_target, get_upvotes, etc. methods below here exactly as they are) ...
    
    def get_author_profile_pic(self, obj):
        profile = getattr(obj.user, 'profile', None)
        if profile and profile.profile_pic:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(profile.profile_pic.url)
        return None

    def get_target(self, obj):
        return obj.submission_type # Returns "Admin" or "Everyone"

    def get_upvotes(self, obj):
        return obj.votes.filter(value=1).count()

    def get_downvotes(self, obj):
        return obj.votes.filter(value=-1).count()

    def get_user_vote(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            vote = obj.votes.filter(user=request.user).first()
            return vote.value if vote else 0
        return 0