from django.db import models
from django.contrib.auth.models import AbstractUser

class theUser(AbstractUser):
  ROLES=[
    ('stud', 'Student'),
    ('prof', 'Professor')
  ]

  role = models.CharField(max_length=20, choices=ROLES)
