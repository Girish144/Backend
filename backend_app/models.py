from django.db import models

# Create your models here.
class college(models.Model):
    name=models.CharField(max_length=60)
    loc=models.CharField(max_length=60)
    pincode=models.IntegerField()
    city=models.CharField(max_length=70)

    def __str__(self):
        return self.name
