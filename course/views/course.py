from rest_framework.response import Response
from rest_framework import status
from django.db.models import Q
from rest_framework.views import APIView
from course.pagination import CustomPaginaton
from course.models import Course
from course.serializers import CourseSerializer


class CourseListCreateView(APIView):
    def get(self, request):
        courses = Course.objects.all()
        paginator = CustomPaginaton()
        paginated_courses = paginator.paginate_queryset(courses, request)

        serializer = CourseSerializer(paginated_courses, many=True)

        return paginator.get_paginated_response(serializer.data)
    

    def post(self, request):
        serializer = CourseSerializer(data=request.data)

        data ={
            "message": "Course created successfully!",
            "status": True,
            "course": serializer.data
        }

        if serializer.is_valid():
            serializer.save()

            return Response(data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

class CourseDetailView(APIView):
    def get_object(self, request, pk):
        try:
            return Course.objects.get(id=pk)
        except:
            return None
        

    def get(self, request, id):
        course = self.get_object(id=id)
        serializer = CourseSerializer(course)

        data ={
            "message": "Course created successfully!",
            "status": True,
            "course": serializer.data
        }    

        if not course:
            return Response({"error": "Course not found"}, status=status.HTTP_404_NOT_FOUND)
        return Response(data)
    

    def put(self, request, id):
        course = self.get_object(id)
        serializer = CourseSerializer(course, data=request.data)

        if not course:
            return Response({"error": "Course not found"}, status=status.HTTP_404_NOT_FOUND)
        elif serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

    def patch(self, request, id):
        course = self.get_object(id)
        serializer = CourseSerializer(course, data=request.data, partial=True)

        if not course:
            return Response({"error": "Course not found"}, status=status.HTTP_404_NOT_FOUND)
        elif serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

    def delete(self, request, id):
        course = self.get_object(id)

        if not course:
            return Response({"error": "Course not found"}, status=status.HTTP_404_NOT_FOUND)
        course.delete()
        return Response({'message': 'Course deleted success!'}, status=status.HTTP_204_NO_CONTENT)
    