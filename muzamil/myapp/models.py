from django.db import models

# Create your models here.

class Student(models.Model):
     BRANCH_CHOICES = (
     ('CSE', 'Computer Science and Engineering'),
     ('ECE', 'Electronics and Communication Engineering'),
     ('ME', 'Mechanical Engineering'),
     ('CE', 'Civil Engineering'),
     ('EE', 'Electrical Engineering'),
     )
     name = models.CharField(max_length=100)
     age = models.IntegerField()
     branch = models.CharField(max_length=3, choices=BRANCH_CHOICES)
     enrollment_date = models.DateField()
     is_active = models.BooleanField(default=True)
     def __str__(self):
         return self.name