from django.urls import path
from course.views.instructor import (
    InstructorListCreateView,
    InstructorDetailView,
)
from course.views.course import (
    CourseListCreateView,
    CourseDetailView,
)


urlpatterns = [
    # Instructor GenericAPIView
    path('instructors/', InstructorListCreateView.as_view(), name='instructor-list'),
    path('instructors/<int:pk>/', InstructorDetailView.as_view(), name='instructor-detail'),

    # Course APIView
    path('courses/', CourseListCreateView.as_view(), name='course list'),
    path('courses/<int:id>/', CourseDetailView.as_view(), name='course-detail'),
]