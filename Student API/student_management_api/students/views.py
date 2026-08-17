from rest_framework import generics
from .models import Student
from .serializers import StudentSerializer
from .filters import StudentFilter

class StudentListCreateView(generics.ListCreateAPIView):

    queryset = Student.objects.all()

    serializer_class = StudentSerializer

    filterset_class = StudentFilter

    search_fields = [
        "first_name",
        "last_name",
        "email",
    ]

    ordering_fields = [
        "first_name",
        "created_at",
    ]

    ordering = [
        "first_name"
    ]

class StudentDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer