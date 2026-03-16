from rest_framework.views import APIView
from rest_framework.response import Response
from accounts.permissions import CustomAccessPermission
from rest_framework import permissions

class MockDocumentListView(APIView):
    # This view requires 'read' access to 'documents'
    permission_classes = [permissions.IsAuthenticated, CustomAccessPermission]
    required_resource = 'documents'
    required_action = 'read'

    def get(self, request):
        documents = [
            {"id": 1, "title": "Top Secret Architecture"},
            {"id": 2, "title": "Company Financials"}
        ]
        return Response(documents)

class MockDocumentCreateView(APIView):
    # This view requires 'write' access to 'documents'
    permission_classes = [permissions.IsAuthenticated, CustomAccessPermission]
    required_resource = 'documents'
    required_action = 'write'

    def post(self, request):
        return Response({"message": "Document created successfully!"}, status=201)

class MockReportListView(APIView):
    permission_classes = [permissions.IsAuthenticated, CustomAccessPermission]
    required_resource = 'reports'
    required_action = 'read'

    def get(self, request):
        return Response([{"id": 101, "name": "Q1 Report"}])

class MockReportDeleteView(APIView):
    permission_classes = [permissions.IsAuthenticated, CustomAccessPermission]
    required_resource = 'reports'
    required_action = 'delete'

    def delete(self, request, pk):
        return Response({"message": f"Report {pk} deleted successfully!"}, status=204)
