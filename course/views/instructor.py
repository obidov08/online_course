from rest_framework import generics, filters
from drf_spectacular.utils import extend_schema, OpenApiParameter, OpenApiExample
from course.models.instructor import Instructor
from course.models.instructor import Instructor
from course.serializers import InstructorSerializer
from course.pagination import CustomPaginaton


@extend_schema(
    summary="O‘qituvchilar ro‘yxati va qo‘shish",
    description="Ushbu endpoint orqali barcha o‘qituvchilar ro‘yxatini olish yoki yangisini yaratish mumkin.",
    parameters=[
        OpenApiParameter(name='search', description='O‘qituvchi ismi yoki mutaxassisligi bo‘yicha qidirish', required=False, type=str),
        OpenApiParameter(name='page', description='Sahifa raqami (pagination uchun)', required=False, type=int),
    ],
    examples=[
        OpenApiExample(
            'O‘qituvchi yaratish misoli',
            value={
                "full_name": "John Doe",
                "email": "john@example.com",
                "phone": "+998901234567",
                "specialization": "Backend Development",
                "joined_date": "2024-10-01"
            }
        ),
    ],
)


class InstructorListCreateView(generics.ListCreateAPIView):
    queryset = Instructor.objects.all().order_by('-id')
    serializer_class = InstructorSerializer
    pagination_class = CustomPaginaton
    filter_backends = [filters.SearchFilter]
    search_fields = ['full_name', 'spacialization']


class InstructorDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Instructor.objects.all()
    serializer_class = InstructorSerializer

