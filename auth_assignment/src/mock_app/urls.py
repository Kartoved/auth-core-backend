from django.urls import path
from .views import MockDocumentListView, MockDocumentCreateView, MockReportListView, MockReportDeleteView

urlpatterns = [
    path('documents/', MockDocumentListView.as_view(), name='documents_list'),
    path('documents/create/', MockDocumentCreateView.as_view(), name='documents_create'),
    path('reports/', MockReportListView.as_view(), name='reports_list'),
    path('reports/<int:pk>/', MockReportDeleteView.as_view(), name='reports_delete'),
]
