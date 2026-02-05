from django.db import models

# Create your models here.
class BusinessRecord(models.Model):
    category=models.CharField(max_length=50)
    numeric_value=models.FloatField()
    date=models.DateField()