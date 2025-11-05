from django.db import models


class Instructor(models.Model):
    full_name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20)
    specialization = models.CharField(max_length=255)
    joined_date = models.DateField()

    def __str__(self):
        return self.full_name
    