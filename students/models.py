from django.db import models


class Student(models.Model):
    student_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=150, verbose_name="Full Name")
    age = models.IntegerField()
    email = models.EmailField()
    course = models.CharField(max_length=100)
    year_level = models.IntegerField()

    def __str__(self):
        return f"{self.student_id} - {self.name}"