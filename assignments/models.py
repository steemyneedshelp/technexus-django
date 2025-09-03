from django.db import models
from users.models import theUser

class assignments(models.Model):
    title = models.CharField(max_length=20, null=False)
    date = models.DateField()
    description = models.TextField(null=True)
    overdue = models.BooleanField(default=False)  # <- simple, stored flag
    created_by = models.ForeignKey(
        theUser,
        on_delete=models.CASCADE,
        related_name="created_assignments",
        null=True,  # you added this to migrate cleanly
        blank=True
    )

    def __str__(self):
        return self.title