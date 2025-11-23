from django.db import models
from Basefolder.models import AbstractModel
from org_app.models import Organization

class Course(AbstractModel):
    course_name = models.CharField(max_length=128, unique=True)
    course_code = models.CharField(max_length=20, unique=True)
    organization = models.ForeignKey(Organization, on_delete=models.SET_NULL, null=True)

class Semester(AbstractModel):
    sem_number = models.PositiveIntegerField()
    course = models.ForeignKey(Course, on_delete=models.CASCADE)

class Subject(AbstractModel):
    subject_name = models.CharField(max_length=128)
    semester = models.ForeignKey(Semester, on_delete=models.CASCADE)

class TechSkill(AbstractModel):
    skill_name = models.CharField(max_length=128)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
