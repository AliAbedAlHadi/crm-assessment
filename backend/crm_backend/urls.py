from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from core import views as core_views
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

router = DefaultRouter()
router.register(r"leads", core_views.LeadViewSet, basename="lead")
router.register(r"contacts", core_views.ContactViewSet, basename="contact")
router.register(r"reminders", core_views.ReminderViewSet, basename="reminder")
router.register(r"correspondence", core_views.CorrespondenceViewSet, basename="correspondence")
router.register(r"users", core_views.UserViewSet, basename="user")
router.register(r"audit-logs", core_views.AuditLogViewSet, basename="auditlog")

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/users/me/", core_views.MeView.as_view(), name="me"),
    path("api/", include(router.urls)),
    path("api/leads/<int:lead_id>/notes/", core_views.NoteListCreateView.as_view(), name="lead-notes"),
    path("api/admin/stats/", core_views.AdminStatsView.as_view(), name="admin-stats"),
    path("api/auth/register/", core_views.RegisterView.as_view(), name="register"),
    path("api/auth/login/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/auth/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
]
