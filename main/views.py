from rest_framework import viewsets
from .models import Student, Group
from .serializers import (
    StudentSerializer,
    GroupSerializer,
    StudentCreateSerializer
)


class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()

    def get_serializer_class(self):
        if self.action == "create":
            return StudentCreateSerializer
        return StudentSerializer


class GroupViewSet(viewsets.ModelViewSet):
    queryset = Group.objects.all()
    serializer_class = GroupSerializer