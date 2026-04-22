from django.urls import path
from .views import ReportUploadView, ReportListView

urlpatterns = [
    path('upload/', ReportUploadView.as_view(), name='report_upload'),
    path('list/', ReportListView.as_view(), name='report_list'),
]