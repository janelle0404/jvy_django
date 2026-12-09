from django.db import models


class Teacher(models.Model):
    teacher_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=150, verbose_name="Full Name")
    age = models.IntegerField()
    email = models.EmailField()
    department = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.teacher_id} - {self.name}"