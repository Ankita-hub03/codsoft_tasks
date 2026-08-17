from rest_framework import generics

from .models import Enrollment
from .serializers import EnrollmentSerializer


class EnrollmentListCreateView(generics.ListCreateAPIView):
    queryset = Enrollment.objects.all()
    serializer_class = EnrollmentSerializer

    # Search
    search_fields = [
        "student__first_name",
        "student__last_name",
        "course__course_name",
    ]

    # Filter
    filterset_fields = [
        "grade",
        "course",
    ]

    # Sorting
    ordering_fields = [
        "enrollment_date",
        "grade",
    ]

    ordering = [
    "-enrollment_date"
]

class EnrollmentDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Enrollment.objects.all()
    serializer_class = EnrollmentSerializer