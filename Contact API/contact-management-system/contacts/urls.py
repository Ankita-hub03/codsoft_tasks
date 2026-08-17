from django.urls import path
from .views import (
    ContactRetrieveUpdateDestroyView,  # Ensure the spelling matches views.py exactly
    ContactListCreateView,
)

urlpatterns = [
    path(
        "contacts/",
        ContactListCreateView.as_view(),
        name="contact-list",
    ),

    path(
        "contacts/<int:pk>/",
        ContactRetrieveUpdateDestroyView.as_view(),
        name="contact-detail",
    ),
]