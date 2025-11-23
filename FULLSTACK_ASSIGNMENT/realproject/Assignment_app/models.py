from django.db import models
from Basefolder.models import AbstractModel
from Academics_app.models import Course, Semester, Subject, TechSkill

class Assignment(AbstractModel):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    semester = models.ForeignKey(Semester, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    tech_skill = models.ForeignKey(TechSkill, on_delete=models.SET_NULL, null=True)
    assignment_name = models.CharField(max_length=128)
    description = models.TextField()
    total_marks = models.IntegerField()
    start_date = models.DateField()
    submission_end = models.DateField()
    assignment_code = models.CharField(max_length=50, unique=True)
