from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import ValidationError
from django.http import FileResponse
# hmmm
from .models import Student, Subject, Result
from .serializers import (
    StudentSerializer,
    SubjectSerializer,
    ResultSerializer
)
from .permissions import IsAdmin, IsStudent
from .pdf_utils import generate_pdf
class StudentViewSet(ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        if Student.objects.filter(user=self.request.user).exists():
            raise ValidationError(
                "Student profile already exists!"
            )

        serializer.save(user=self.request.user)
class SubjectViewSet(ModelViewSet):
    queryset = Subject.objects.all()
    serializer_class = SubjectSerializer
    permission_classes = [IsAdmin]
class ResultViewSet(ModelViewSet):
    queryset = Result.objects.all()
    serializer_class = ResultSerializer

    def get_permissions(self):
        if self.action in [
            "create",
            "update",
            "partial_update",
            "destroy"
        ]:
            permission_classes = [IsAdmin]
        else:
            permission_classes = [IsStudent]

        return [permission() for permission in permission_classes]
    def get_queryset(self):
        user = self.request.user

        if user.is_staff:
            return Result.objects.all()

        return Result.objects.filter(
            student=user.student
        )

    # ✅ PDF Download
    @action(
        detail=False,
        methods=["get"],
        permission_classes=[IsStudent]
    )
    def download_pdf(self, request):

        student = request.user.student
        results = Result.objects.filter(student=student)

        pdf = generate_pdf(student, results)

        return FileResponse(
            pdf,
            as_attachment=True,
            filename="result.pdf"
        )