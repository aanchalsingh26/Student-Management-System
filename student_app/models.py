
from django.db import models
from django.utils import timezone

class Student(models.Model):
    DEPT_CHOICES = [
        ('CE','Chemical Engineering'),
        ('CEE','Computer Engineering'),
        ('EEE','Electrical Engineering'),
        ('ME','Mechanical Engineering'),
        ('Civil','Civil Engineering'),
        ('AE','Aerospace Engineering'),
        ('BE','Biomedical Engineering'),
        ('CS','Software Engineering'),
        ('IE','Industrial Engineering')
    ]

    name = models.CharField(max_length=100)
    roll_no = models.CharField(max_length=20, unique=True)
    email = models.EmailField()
    department = models.CharField(max_length=10, choices=DEPT_CHOICES, default='CS')
    admission_date = models.DateTimeField(default=timezone.now)
    bio = models.TextField(blank=True)

    def __str__(self):
        return self.name

