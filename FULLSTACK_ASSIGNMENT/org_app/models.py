from django.db import models
from Basefolder.models import AbstractModel

class Organization(AbstractModel):
    name = models.CharField(max_length=128)
    org_code = models.CharField(max_length=32, unique=True)
    is_active = models.BooleanField(default=True)
