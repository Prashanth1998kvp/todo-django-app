from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    mobile = models.CharField(max_length=15, unique=True)

    def __str__(self):
        return f"{self.user.username} ({self.mobile})"


class TODOO(models.Model):
    srno = models.AutoField(primary_key=True)
    title = models.CharField(max_length=100)  # increased length for flexibility
    date = models.DateField(null=True, blank=True)
    status = models.BooleanField(default=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="todos")

    def __str__(self):
        return f"{self.title} - {self.user.username}"