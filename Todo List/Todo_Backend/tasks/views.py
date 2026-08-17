from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .filters import TaskFilter
from .models import Task
from .serializers import TaskSerializer
from .permissions import IsTaskOwner
from drf_spectacular.utils import extend_schema
from config.responses import success_response

@extend_schema(
    summary="List and create tasks",
    description=(
        "Retrieve the authenticated user's tasks "
        "or create a new task."
    ),
)



class TaskListCreateView(generics.ListCreateAPIView):

    serializer_class = TaskSerializer

    permission_classes = [
        IsAuthenticated,
    ]

    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter,
    ]

    filterset_class = TaskFilter

    search_fields = [
        'title',
        'description',
    ]

    ordering_fields = [
        'created_at',
        'updated_at',
        'due_date',
        'title',
        'priority',
    ]

    ordering = ['-created_at']

    def get_queryset(self):

        return Task.objects.filter(
            user=self.request.user
        )

    def perform_create(self, serializer):

        serializer.save(
            user=self.request.user
        )


class TaskDetailView(generics.RetrieveUpdateDestroyAPIView):

    serializer_class = TaskSerializer

    permission_classes = [
        IsAuthenticated,
        IsTaskOwner,
    ]

    def get_queryset(self):

        return Task.objects.all()


class TaskCompleteView(generics.UpdateAPIView):

    serializer_class = TaskSerializer

    permission_classes = [
        IsAuthenticated,
        IsTaskOwner,
    ]

    http_method_names = ['patch']

    def get_queryset(self):

        return Task.objects.all()

    def patch(self, request, *args, **kwargs):

        task = self.get_object()

        task.status = True

        task.save(
            update_fields=[
                'status',
                'updated_at'
            ]
        )

        serializer = self.get_serializer(task)

        return success_response(
    data=serializer.data,
    message="Task marked as completed.",
    status_code=status.HTTP_200_OK,
)


class TaskPendingView(generics.UpdateAPIView):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated, IsTaskOwner]
    http_method_names = ['patch']

    def get_queryset(self):
        # Restrict queryset to only the authenticated user's tasks
        return Task.objects.filter(owner=self.request.user)

    def patch(self, request, *args, **kwargs):
        task = self.get_object()

        task.status = False
        task.save(update_fields=['status'])  # Django auto_now updates auto_now=True fields automatically

        serializer = self.get_serializer(task)

        # Properly indented inside the patch method
        return success_response(
            data=serializer.data,
            message="Task marked as pending.",
            status_code=status.HTTP_200_OK,
        )