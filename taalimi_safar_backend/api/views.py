from django.utils import timezone
from datetime import timedelta
from rest_framework import viewsets, filters
from rest_framework.decorators import action
from django.db.models import Q
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import status, permissions , generics
from academics.models import Course
from career_industry.models import IndustryProgram, IndustryCategory
from quotes.models import Quote
from scholarships.models import Scholarship, ScholarshipCategory, ScholarshipType
from skill_development.models import SkillCategory, SkillProgram, SkillModule
from religious_studies.models import Religion, ReligiousProgram
from jobs.models import Job
from diploma.models import DiplomaCategory, DiplomaProgram, DiplomaInstitute, DiplomaResource
from schemes.models import Scheme, SchemeCategory
from internships.models import Internship, InternshipCategory
from womens_empowerment.models import WomenCategory, WomenProgram, ProgramResource, ProgramVideo, SupportContact, SupportOrganization, GovernmentScheme, WomensEmpowermentFAQ
from important_dates.models import ImportantCategory, ImportantProgram, ImportantDate
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404

from community.models import Answer, Question, Vote, Category
from .serializers import (
    CourseSerializer, IndustryProgramSerializer, QuoteSerializer,
    ScholarshipCategorySerializer, ScholarshipSerializer, ScholarshipTypeSerializer,
    SkillCategorySerializer, SkillProgramSerializer, SkillModuleSerializer,
    ReligionSerializer, ReligiousProgramDetailSerializer, JobSerializer,
    InternshipSerializer, InternshipCategorySerializer, SchemeSerializer,
    SchemeCategorySerializer, DiplomaCategoryWithProgramsSerializer,
    DiplomaProgramSerializer, DiplomaProgramDetailSerializer,
    DiplomaInstituteSerializer, DiplomaResourceSerializer, WomenCategorySerializer,
    WomenProgramListSerializer, WomenProgramDetailSerializer, ProgramVideoSerializer,
    ProgramResourceSerializer, SupportContactSerializer, SupportOrganizationSerializer,
    GovernmentSchemeSerializer, ProgramFAQSerializer, IndustryCategorySerializer,
    ImportantCategorySerializer, ImportantProgramSerilizer, ImportantDateSerializer,
    CommunityQuestionSerializer,CommunityAnswerSerializer
)

class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all().order_by('-id')
    serializer_class = CourseSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['title', 'eligibility', 'description', 'title_hi', 'title_ur', 'description_hi', 'description_ur']

class QuoteViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Quote.objects.all().order_by('-created_at')
    serializer_class = QuoteSerializer

class ScholarshipCategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = ScholarshipCategory.objects.all()
    serializer_class = ScholarshipCategorySerializer

class ScholarshipTypeViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = ScholarshipType.objects.all()
    serializer_class = ScholarshipTypeSerializer

class ScholarshipViewSet(viewsets.ModelViewSet):
    queryset = Scholarship.objects.all().order_by('-created_at')
    serializer_class = ScholarshipSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['category', 'scholarship_type', 'status']

class SkillCategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = SkillCategory.objects.all()
    serializer_class = SkillCategorySerializer

class SkillProgramViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = SkillProgram.objects.all()
    serializer_class = SkillProgramSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        category_id = self.request.query_params.get("category")
        level = self.request.query_params.get("level")
        mode = self.request.query_params.get("mode")
        search = self.request.query_params.get("search") 

        if category_id: queryset = queryset.filter(category_id=category_id)
        if level: queryset = queryset.filter(level=level)
        if mode: queryset = queryset.filter(mode=mode)
        if search:
            queryset = queryset.filter(
                Q(name__icontains=search) | Q(provider_name__icontains=search) | Q(overview__icontains=search)
            )
        return queryset

class SkillModuleViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = SkillModule.objects.all()
    serializer_class = SkillModuleSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        program_id = self.request.query_params.get("program")
        if program_id: queryset = queryset.filter(program_id=program_id)
        return queryset

class ReligionViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Religion.objects.all().prefetch_related('programs')
    serializer_class = ReligionSerializer

class ReligiousProgramViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = ReligiousProgram.objects.all().order_by('id')
    serializer_class = ReligiousProgramDetailSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['religion']
    search_fields = ['program_name', 'program_name_hi', 'program_name_ur', 'description', 'description_hi', 'description_ur']

class JobViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Job.objects.filter(is_active=True).order_by('-created_at')
    serializer_class = JobSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = {
        'category': ['exact'], 'is_remote': ['exact'], 'experience_required': ['exact'],
        'location_state': ['exact'], 'job_type': ['exact'], 'domain': ['exact'],
    }
    search_fields = [
        'title', 'title_hi', 'title_ur', 'organization_name', 'organization_name_hi', 'organization_name_ur',
        'domain', 'domain_hi', 'domain_ur', 'job_description', 'job_description_hi', 'job_description_ur',
        'skills_required', 'skills_required_hi', 'skills_required_ur',
    ]

class InternshipCategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = InternshipCategory.objects.all()
    serializer_class = InternshipCategorySerializer

class InternshipViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Internship.objects.all().order_by('-created_at')
    serializer_class = InternshipSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = {
        'category': ['exact'], 'mode': ['exact'], 'internship_type': ['exact'], 
        'year_of_study': ['exact', 'in'], 'domain': ['exact', 'icontains'],   
        'location': ['exact', 'icontains'], 'stipend_amount': ['gte', 'lte'],   
        'ppo_opportunity': ['exact'], 'certificate_provided': ['exact'], 
    }
    search_fields = [
        'title', 'title_hi', 'title_ur', 'organization_name', 'organization_name_hi', 'organization_name_ur',
        'domain', 'domain_hi', 'domain_ur', 'location', 'location_hi', 'location_ur',
        'skills_required', 'skills_required_hi', 'skills_required_ur',
    ]

    @action(detail=False, methods=['get'], url_path='list')
    def list_internships(self, request):
        queryset = self.filter_queryset(self.get_queryset())
        category_id = request.query_params.get('category_id')
        if category_id: queryset = queryset.filter(category_id=category_id)
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'], url_path='categories')
    def get_categories(self, request):
        categories = InternshipCategory.objects.all()
        serializer = InternshipCategorySerializer(categories, many=True)
        return Response(serializer.data)
    
class SchemeCategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = SchemeCategory.objects.all().order_by('name')
    serializer_class = SchemeCategorySerializer

class SchemeViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Scheme.objects.filter(is_active=True).order_by('-created_at')
    serializer_class = SchemeSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['category', 'state', 'status']
    search_fields = ['title', 'introduced_by', 'target_audience', 'state__name','title_hi','title_ur']
    ordering_fields = ['created_at', 'last_date_to_apply']

class DiplomaCategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = DiplomaCategory.objects.all()
    serializer_class = DiplomaCategoryWithProgramsSerializer

class DiplomaProgramViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = DiplomaProgram.objects.all().order_by('-id')
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['category']
    search_fields = ['name', 'name_hi', 'name_ur', 'institute_name']

    def get_serializer_class(self):
        if self.action == 'retrieve': return DiplomaProgramDetailSerializer
        return DiplomaProgramSerializer

class DiplomaInstituteViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = DiplomaInstitute.objects.all()
    serializer_class = DiplomaInstituteSerializer

class DiplomaResourceViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = DiplomaResource.objects.all()
    serializer_class = DiplomaResourceSerializer

class WomenCategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = WomenCategory.objects.all()
    serializer_class = WomenCategorySerializer

class WomenProgramViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = WomenProgram.objects.all().order_by('-id')
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['category']
    search_fields = ['title', 'title_hi', 'title_ur']

    def get_serializer_class(self):
        if self.action == 'retrieve': return WomenProgramDetailSerializer
        return WomenProgramListSerializer

class ProgramVideoViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = ProgramVideo.objects.all()
    serializer_class = ProgramVideoSerializer

class ProgramResourceViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = ProgramResource.objects.all()
    serializer_class = ProgramResourceSerializer

class SupportContactViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = SupportContact.objects.all()
    serializer_class = SupportContactSerializer

class SupportOrganizationViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = SupportOrganization.objects.all()
    serializer_class = SupportOrganizationSerializer

class GovernmentSchemeViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = GovernmentScheme.objects.all()
    serializer_class = GovernmentSchemeSerializer

class ProgramFAQViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = WomensEmpowermentFAQ.objects.all()
    serializer_class = ProgramFAQSerializer

class IndustryCategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = IndustryCategory.objects.filter(is_active=True)
    serializer_class = IndustryCategorySerializer

class IndustryProgramViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = IndustryProgram.objects.filter(is_active=True).order_by('-id')
    serializer_class = IndustryProgramSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        category_id = self.request.query_params.get('category')
        if category_id: queryset = queryset.filter(category_id=category_id)
        demand_level = self.request.query_params.get('demand_level')
        if demand_level: queryset = queryset.filter(demand_level__iexact=demand_level)
        is_featured = self.request.query_params.get('is_featured')
        if is_featured and is_featured.lower() == 'true': queryset = queryset.filter(is_featured=True)
        return queryset
   
class ImportantCategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = ImportantCategory.objects.filter(is_active=True)
    serializer_class = ImportantCategorySerializer

class ImportantProgramViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = ImportantProgramSerilizer
        
    def get_queryset(self):
        queryset = ImportantProgram.objects.filter(is_active=True).prefetch_related('important_dates','application_steps','exam_stages','exam_patterns','program_syllabus','preparation_strategies','importantdatefaq_set')
        category_id = self.request.query_params.get('category',None)
        if category_id is not None: queryset = queryset.filter(category_id=category_id)
        return queryset
    
class ImportantDateViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = ImportantDateSerializer

    def get_queryset(self):
        today = timezone.now().date()
        queryset = ImportantDate.objects.filter(date__gte=today).select_related('program').order_by('date')
        timeframe = self.request.query_params.get('timeframe', None)
        if timeframe == 'week': queryset = queryset.filter(date__lte=today + timedelta(days=7))
        elif timeframe == 'month': queryset = queryset.filter(date__lte=today + timedelta(days=30))
        return queryset
    

#Community 
class CommunityFeedView(generics.ListAPIView):
    serializer_class = CommunityQuestionSerializer
    permissions_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Question.objects.filter(
            submission_type__iexact= "Everyone",
            is_approved = True
        ).order_by('created_at')
    
class MyQuestionsView(generics.ListAPIView):
    """Returns questions created by the logged-in user"""
    serializer_class = CommunityQuestionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Question.objects.filter(user=self.request.user).order_by('-created_at')


class SubmitQuestionView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        # 1. Grab EXACTLY what Android is sending in the JSON
        category_id = request.data.get('category')       # This is an Int (e.g., 1)
        text_en = request.data.get('text_en')
        
        # 🔥 FIX 1: Android sends the key 'submission_type', not 'target'
        android_target = request.data.get('submission_type', 'Everyone')

        # 2. 🔥 FIX 2: Look up the category by its ID, not its name
        try:
            category = Category.objects.get(id=category_id)
        except Category.DoesNotExist:
            # Fallback just in case the ID doesn't exist so the app doesn't crash
            category = Category.objects.first() 

        # 3. Save the question
        question = Question.objects.create(
            user=request.user,
            category=category,
            text_en=text_en,
            submission_type=android_target,
            is_approved=False # Admin must approve first
        )

        return Response({"message": "Question submitted for approval"}, status=status.HTTP_201_CREATED)

class AddAnswerView(APIView):
    """Adds a reply to a specific question"""
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, pk):
        question = get_object_or_404(Question, pk=pk)
        text = request.data.get('text')

        Answer.objects.create(
            question=question,
            user=request.user,
            text=text,
            is_admin=request.user.is_staff
        )
        return Response({"message": "Answer added successfully"}, status=status.HTTP_201_CREATED)

class ToggleVoteView(APIView):
    """Handles Upvoting and Downvoting"""
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, pk):
        question = get_object_or_404(Question, pk=pk)
        vote_value = request.data.get('vote')

        if vote_value == 0:
            # If 0 is sent, it means the user is removing their vote
            Vote.objects.filter(user=request.user, question=question).delete()
        else:
            # Create or Update the vote
            Vote.objects.update_or_create(
                user=request.user, 
                question=question,
                defaults={'value': vote_value}
            )

        return Response({"message": "Vote updated"}, status=status.HTTP_200_OK)
    
