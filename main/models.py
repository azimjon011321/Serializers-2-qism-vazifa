from django.db import models


class Group(models.Model):
    name = models.CharField(max_length=100,unique=True)
    room = models.IntegerField()


    def __str__(self):
        return self.name


class Student(models.Model):
    group = models.ForeignKey(
        Group,
        on_delete=models.CASCADE,
        related_name='students'

    )
    full_name = models.CharField(max_length=150)
    age = models.IntegerField()
    score = models.IntegerField()
    secret_code = models.CharField(max_length=100)
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name



