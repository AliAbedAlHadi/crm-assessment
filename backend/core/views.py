from rest_framework import viewsets, generics, permissions
from rest_framework.response import Response
from rest_framework.decorators import action
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import Lead, Contact, Note, Reminder, Correspondence, User, AuditLog
from .serializers import (
    LeadSerializer, ContactSerializer, NoteSerializer, ReminderSerializer,
    CorrespondenceSerializer, RegisterSerializer, UserSerializer,
    AdminCreateUserSerializer, AuditLogSerializer
)
from .permissions import LeadContactDeletePermission, ManagerOnly
from .filters import LeadFilter
from .tasks import send_reminder

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

class MeView(generics.RetrieveAPIView):
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user

class LeadViewSet(viewsets.ModelViewSet):
    queryset = Lead.objects.all().order_by("-created_at")
    serializer_class = LeadSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = LeadFilter
    search_fields = ["name", "status", "owner__username"]
    ordering_fields = ["created_at", "updated_at", "name"]
    permission_classes = [permissions.IsAuthenticated, LeadContactDeletePermission]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    def perform_update(self, serializer):
        instance = self.get_object()
        instance._changed_by = self.request.user
        serializer.save()

class ContactViewSet(viewsets.ModelViewSet):
    queryset = Contact.objects.all().order_by("-created_at")
    serializer_class = ContactSerializer
    permission_classes = [permissions.IsAuthenticated, LeadContactDeletePermission]

    def get_queryset(self):
        qs = super().get_queryset()
        lead = self.request.query_params.get("lead")
        if lead:
            qs = qs.filter(lead_id=lead)
        return qs

    def perform_update(self, serializer):
        instance = self.get_object()
        instance._changed_by = self.request.user
        serializer.save()

class NoteListCreateView(generics.ListCreateAPIView):
    serializer_class = NoteSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        lead_id = self.kwargs.get("lead_id")
        return Note.objects.filter(lead_id=lead_id).order_by("-created_at")

    def perform_create(self, serializer):
        lead_id = self.kwargs.get("lead_id")
        serializer.save(lead_id=lead_id, created_by=self.request.user)

class ReminderViewSet(viewsets.ModelViewSet):
    queryset = Reminder.objects.all()
    serializer_class = ReminderSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        reminder = serializer.save(created_by=self.request.user)
        send_reminder.apply_async(args=[reminder.id, reminder.lead_id, reminder.reminder_text], eta=reminder.remind_at)

class CorrespondenceViewSet(viewsets.ModelViewSet):
    queryset = Correspondence.objects.all()
    serializer_class = CorrespondenceSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all().order_by('id')
    permission_classes = [permissions.IsAuthenticated, ManagerOnly]

    def get_serializer_class(self):
        if self.action in ["create"]:
            return AdminCreateUserSerializer
        return UserSerializer

    def perform_create(self, serializer):
        serializer.save()

    def perform_update(self, serializer):
        # Restrict updates to role and email only
        allowed = {k: v for k, v in serializer.validated_data.items() if k in {"role", "email"}}
        instance = self.get_object()
        for k, v in allowed.items():
            setattr(instance, k, v)
        instance.save()

class AuditLogViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = AuditLog.objects.all().order_by('-changed_at')
    serializer_class = AuditLogSerializer
    permission_classes = [permissions.IsAuthenticated, ManagerOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ["entity_type", "entity_id", "changed_by"]
    search_fields = ["entity_type", "changes"]
    ordering_fields = ["changed_at"]

class AdminStatsView(generics.GenericAPIView):
    permission_classes = [permissions.IsAuthenticated, ManagerOnly]

    def get(self, request):
        data = {
            "users": User.objects.count(),
            "leads": Lead.objects.count(),
            "contacts": Contact.objects.count(),
            "reminders": Reminder.objects.count(),
            "correspondence": Correspondence.objects.count(),
        }
        return Response(data)

