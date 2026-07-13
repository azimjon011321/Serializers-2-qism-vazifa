from rest_framework import serializers
from rest_framework.validators import UniqueValidator
from .models import Group, Student


class StudentSerializer(serializers.ModelSerializer):
    group_name = serializers.SerializerMethodField()

    full_name = serializers.CharField(
        validators=[
            UniqueValidator(
                queryset=Student.objects.all(),
                message="Bu ism allaqachon mavjud"
            )
        ]
    )

    created = serializers.DateTimeField(read_only=True)
    secret_code = serializers.CharField(write_only=True)

    class Meta:
        model = Student
        fields = "__all__"

    def get_group_name(self, obj):
        return obj.group.name

    def validate_age(self, value):
        if value < 15 or value > 40:
            raise serializers.ValidationError("Yosh 15-40 oralig'ida bo'lishi kerak")
        return value

    def validate_score(self, value):
        if value < 0 or value > 100:
            raise serializers.ValidationError("Ball 0-100 oralig'ida bo'lishi kerak")
        return value

    def validate(self, data):
        if data["score"] < 50 and data["age"] > 25:
            raise serializers.ValidationError(
                "25 yoshdan kattalar uchun ball 50 dan kam bo'lmasligi kerak"
            )
        return data


class GroupSerializer(serializers.ModelSerializer):
    students = StudentSerializer(many=True, read_only=True)

    class Meta:
        model = Group
        fields = "__all__"


class StudentCreateSerializer(serializers.ModelSerializer):
    group = GroupSerializer()

    class Meta:
        model = Student
        fields = "__all__"

    def create(self, validated_data):
        group_data = validated_data.pop("group")
        group = Group.objects.create(**group_data)
        student = Student.objects.create(group=group, **validated_data)
        return student