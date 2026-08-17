from rest_framework import generics

from .models import Course
from .serializers import CourseSerializer


class CourseListCreateView(generics.ListCreateAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer

    # Search
    search_fields = [
        "course_name",
        "course_code",
    ]

    # Filter
    filterset_fields = [
        "semester",
        "credits",
    ]

    # Sorting
    ordering_fields = [
        "course_name",
        "credits",
        "semester",
    ]

    ordering = [
    "course_name"
]

class CourseDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer