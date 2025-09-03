from django.urls import path
from .views import AssignmentListCreateView, AssignmentDetailView

urlpatterns = [
    path("assignments/", AssignmentListCreateView.as_view(), name="assignments-list-create"),
    path("assignments/<int:pk>/", AssignmentDetailView.as_view(), name="assignments-detail"),
]
