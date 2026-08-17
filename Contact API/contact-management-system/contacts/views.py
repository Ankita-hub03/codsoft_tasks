from rest_framework import filters, generics, status
from django_filters.rest_framework import DjangoFilterBackend
from .models import Contact
from .pagination import ContactPagination
from .serializers import ContactSerializer
from common.response import api_response
from django.urls import reverse


class ContactRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer
    pagination_class = ContactPagination

    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]

    search_fields = [
        "first_name",
        "last_name",
        "email",
        "phone",
        "company",
    ]

    ordering_fields = [
        "first_name",
        "last_name",
        "company",
        "created_at",
    ]

    ordering = [
        "first_name",
        "last_name",
    ]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return api_response(
            success=True,
            message="Contact created successfully.",
            data=serializer.data,
            status_code=status.HTTP_201_CREATED,
        )

class ContactListCreateView(generics.ListCreateAPIView):
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer
    pagination_class = ContactPagination

    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]

    search_fields = [
        "first_name",
        "last_name",
        "email",
        "phone",
        "company",
    ]

    ordering_fields = [
        "first_name",
        "last_name",
        "company",
        "created_at",
    ]

    ordering = [
        "first_name",
        "last_name",
    ]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return api_response(
            success=True,
            message="Contact created successfully.",
            data=serializer.data,
            status_code=status.HTTP_201_CREATED,
        )