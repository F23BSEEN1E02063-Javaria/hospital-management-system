from rest_framework import generics, permissions
from .models import Report
from .serializers import ReportSerializer


# 🔐 Doctor Only Permission
class IsDoctor(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == "doctor"


# 🔹 UPLOAD REPORT (Doctor only)
class ReportUploadView(generics.CreateAPIView):
    queryset = Report.objects.all()
    serializer_class = ReportSerializer
    permission_classes = [IsDoctor]


# 🔹 LIST REPORTS (Doctor + Patient)
class ReportListView(generics.ListAPIView):
    serializer_class = ReportSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user

        if user.role == "doctor":
            return Report.objects.filter(doctor__user=user)

        if user.role == "patient":
            return Report.objects.filter(patient__user=user)

        return Report.objects.all()